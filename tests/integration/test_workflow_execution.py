"""HTTP workflow coverage with temporary test data and no external services."""

import asyncio
import importlib
import json
import sys
from collections import Counter

import httpx
import pytest
from fastapi.testclient import TestClient
from pydantic import ValidationError

from services.agentic.execution import execute_workflow
from services.m1_gateway import routes
from services.m1_gateway.main import app
from services.m2_backend.repositories.memory import MemoryRepository
from services.m2_backend.services.backend import BackendService
from services.m11_verdict.engine import compute_verdict
from services.shared.schemas import (
    DIMENSION_NAMES,
    StudentProfile,
    VerdictInput,
    WorkflowRequest,
)

ORIGINAL_ASYNC_CLIENT = httpx.AsyncClient


def request_payload():
    return WorkflowRequest(
        profile=StudentProfile(
            user_id="workflow-user",
            hours_per_week=10,
            weeks_available=8,
            team_size=1,
            profile_version=1,
        ),
        niche_wish="Python documentation",
        idea="Python documentation explorer",
    )


def evidence_items():
    return [
        {
            "evidence_id": f"card-{index}#quote",
            "card_id": f"card-{index}",
            "quote": "Python documentation describes functions and modules.",
            "source": "Python documentation",
            "url": f"https://docs.python.org/3/tutorial/{index}.html",
            "retrieved_at": "2026-12-04T00:00:00Z",
        }
        for index in range(3)
    ]


def recorded_scores(value=4):
    return [
        {
            "dimension": name,
            "score": value,
            "confidence": 0.9,
            "evidence_ids": [item["evidence_id"] for item in evidence_items()],
            "reason": "Recorded test assessment",
            "rubric_version": "evidence-rubric-v1",
            "model": "recorded-v1",
        }
        for name in DIMENSION_NAMES
    ]


def downstream_handler(calls, *, evidence=None, override=None):
    """Fail closed on unexpected URLs; M11 always uses the actual engine."""

    def handle(request):
        body = json.loads(request.content)
        path = request.url.path
        calls.append((path, body))
        if override:
            response = override(request, body)
            if response is not None:
                return response
        if path == "/search":
            return httpx.Response(
                200,
                json={
                    "query": body["query"],
                    "results": evidence_items() if evidence is None else evidence,
                    "total_found": 3 if evidence is None else len(evidence),
                },
            )
        if path == "/generate":
            return httpx.Response(
                200,
                json={
                    "ideas": [
                        {"title": title, "summary": title, "evidence_ids": [body["evidence"][0]["evidence_id"]]}
                        for title in ("Lower ranked Python", "Higher ranked Python")
                    ],
                    "rounds": 1,
                    "reviews": [
                        {"title": title, "gaps": [], "objections": []}
                        for title in ("Lower ranked Python", "Higher ranked Python")
                    ],
                },
            )
        if path == "/score":
            return httpx.Response(
                200,
                json={
                    "scores": recorded_scores(
                        4 if "Higher" in body["idea"]["text"] else 3
                    )
                },
            )
        if path == "/verdict":
            return httpx.Response(
                200,
                json=compute_verdict(VerdictInput.model_validate(body)).model_dump(
                    mode="json"
                ),
            )
        pytest.fail(f"Unexpected internal request: {request.url}")

    return handle


def collect(handler, kind="validate"):
    async def run():
        async with ORIGINAL_ASYNC_CLIENT(
            transport=httpx.MockTransport(handler)
        ) as client:
            return [
                event
                async for event in execute_workflow(
                    "test-run", kind, request_payload(), client
                )
            ]

    return asyncio.run(run())


@pytest.mark.parametrize("kind", ["discover", "validate"])
def test_execution_delivers_cited_six_dimension_verdict_and_ranks(kind):
    calls = []
    events = collect(downstream_handler(calls), kind)
    assert events[-1]["event"] == events[-1]["status"] == "completed"
    assert [event["step_id"] for event in events] == list(range(1, len(events) + 1))
    result = events[-1]["result"]
    assert len(result["ideas"]) == (2 if kind == "discover" else 1)
    known = {item["evidence_id"] for item in result["evidence"]}
    for idea in result["ideas"]:
        verdict = idea["verdict"]
        assert {score["dimension"] for score in verdict["scores"]} == set(
            DIMENSION_NAMES
        )
        assert all(set(score["evidence_ids"]) == known for score in verdict["scores"])
        assert verdict["run_id"] == "test-run"
        assert verdict["profile_version"] == 1
        assert verdict["verdict"] != "INSUFFICIENT EVIDENCE"
    if kind == "discover":
        assert result["ideas"][0]["title"] == "Higher ranked Python"
        assert (
            result["ideas"][0]["verdict"]["score"]
            > result["ideas"][1]["verdict"]["score"]
        )
    assert Counter(path for path, _ in calls)["/generate"] == (kind == "discover")


def test_configured_m10_is_attempted_before_m9_fallback(monkeypatch):
    monkeypatch.setenv("M10_URL", "http://m10-scorer")
    hosts = []
    fallback = downstream_handler([])

    def handler(request):
        hosts.append(request.url.host)
        return fallback(request)

    events = collect(handler)
    assert events[-1]["event"] == "completed"
    assert hosts == ["m6-knowledge-base", "m10-scorer", "m11-verdict"]


@pytest.mark.parametrize("mutation", ["unknown", "missing", "rubric", "incomplete"])
def test_invalid_m10_output_falls_back_before_verdict(monkeypatch, mutation):
    monkeypatch.setenv("M10_URL", "http://m10-scorer")
    monkeypatch.setenv("M10_RUBRIC_VERSION", "model-rubric")
    calls = []

    def override(request, body):
        if request.url.host != "m10-scorer":
            return None
        scores = recorded_scores()
        for score in scores:
            score["rubric_version"] = "model-rubric"
        if mutation == "unknown":
            scores[0]["evidence_ids"] = ["not-retrieved"]
        elif mutation == "missing":
            scores[0]["evidence_ids"] = []
        elif mutation == "rubric":
            scores[0]["rubric_version"] = "wrong-rubric"
        else:
            scores.pop()
        return httpx.Response(200, json={"scores": scores})

    events = collect(downstream_handler(calls, override=override))
    assert any(event["event"] == "scoring_fallback" for event in events)
    assert events[-1]["event"] == "completed"
    assert any("M10 unavailable" in item for item in events[-1]["result"]["limitations"])
    verdict = next(body for path, body in calls if path == "/verdict")
    assert verdict["rubric_version"] == "evidence-rubric-v1"
    assert all(score["evidence_ids"] == [item["evidence_id"] for item in evidence_items()]
               for score in verdict["scores"])


def test_invalid_m10_and_m9_outputs_never_reach_verdict(monkeypatch):
    monkeypatch.setenv("M10_URL", "http://m10-scorer")
    calls = []

    def override(request, body):
        if request.url.path == "/score":
            scores = recorded_scores()
            scores[0]["evidence_ids"] = ["not-retrieved"]
            return httpx.Response(200, json={"scores": scores})

    with pytest.raises(ValueError, match="unknown evidence"):
        collect(downstream_handler(calls, override=override))
    assert [path for path, _ in calls] == ["/search", "/score", "/score"]


@pytest.mark.parametrize("kind", ["discover", "validate"])
def test_no_evidence_abstains_without_generator_or_scorer(kind):
    calls = []
    result = collect(downstream_handler(calls, evidence=[]), kind)[-1]["result"]
    verdict = result["ideas"][0]["verdict"]
    assert verdict["verdict"] == "INSUFFICIENT EVIDENCE"
    assert len(verdict["scores"]) == 6
    assert all(
        score["confidence"] == 0 and not score["evidence_ids"]
        for score in verdict["scores"]
    )
    assert result["evidence"] == []
    assert any("No relevant" in limitation for limitation in result["limitations"])
    assert [path for path, _ in calls] == ["/search", "/verdict"]


@pytest.mark.parametrize(
    "mutation", ["unknown", "missing", "incomplete", "duplicate", "rubric"]
)
def test_rejects_uncited_or_malformed_scorer_output(mutation):
    def override(request, body):
        if request.url.path != "/score":
            return None
        scores = recorded_scores()
        if mutation == "unknown":
            scores[0]["evidence_ids"] = ["not-retrieved"]
        elif mutation == "missing":
            scores[0]["evidence_ids"] = []
        elif mutation == "incomplete":
            scores.pop()
        elif mutation == "rubric":
            scores[0]["rubric_version"] = "unrequested-rubric"
        else:
            scores[-1] = scores[0]
        return httpx.Response(200, json={"scores": scores})

    calls = []
    with pytest.raises((ValueError, ValidationError)):
        collect(downstream_handler(calls, override=override))
    assert "/verdict" not in [path for path, _ in calls]


@pytest.mark.parametrize(
    "path,body",
    [
        ("/search", {"results": "invalid"}),
        ("/score", {"scores": [{"dimension": "unknown"}]}),
        ("/verdict", {"verdict": "GO"}),
        ("/generate", {"ideas": [{"title": 9, "summary": "Python"}]}),
    ],
)
def test_malformed_dependency_schema_never_completes(path, body):
    def override(request, payload):
        return httpx.Response(200, json=body) if request.url.path == path else None

    with pytest.raises((ValueError, ValidationError)):
        collect(
            downstream_handler([], override=override),
            "discover" if path == "/generate" else "validate",
        )


@pytest.mark.parametrize("recover", [True, False])
def test_timeout_has_one_retry_and_propagates_final_failure(recover):
    attempts = []

    def override(request, body):
        if request.url.path == "/search":
            attempts.append(request)
            if not recover or len(attempts) == 1:
                raise httpx.ReadTimeout("private-token-must-not-leak", request=request)

    handler = downstream_handler([], override=override)
    if recover:
        assert collect(handler)[-1]["event"] == "completed"
    else:
        with pytest.raises(httpx.ReadTimeout):
            collect(handler)
    assert len(attempts) == 2


@pytest.fixture
def gateway_http(monkeypatch):
    service = BackendService(MemoryRepository())
    monkeypatch.setattr(routes, "service", service)
    monkeypatch.setattr(routes, "limiter", routes.RateLimiter())
    calls = []
    downstream = downstream_handler(calls)

    async def handle(request):
        assert request.url.path == "/execute"
        payload = json.loads(request.content)
        async with ORIGINAL_ASYNC_CLIENT(
            transport=httpx.MockTransport(downstream)
        ) as client:
            events = [
                event
                async for event in execute_workflow(
                    payload["run_id"],
                    payload["kind"],
                    WorkflowRequest.model_validate(payload["request"]),
                    client,
                )
            ]
        return httpx.Response(
            200,
            text="\n".join(json.dumps(event) for event in events),
            headers={"content-type": "application/x-ndjson"},
        )

    transport = httpx.MockTransport(handle)
    monkeypatch.setattr(
        httpx,
        "AsyncClient",
        lambda *args, **kwargs: ORIGINAL_ASYNC_CLIENT(
            *args, **{**kwargs, "transport": transport}
        ),
    )
    with TestClient(app) as client:
        auth = client.post(
            "/auth/register",
            json={"email": "workflow@example.com", "password": "correct horse"},
        ).json()
        headers = {"Authorization": f"Bearer {auth['token']}"}
        yield client, headers, service, calls


@pytest.mark.parametrize("kind", ["discover", "validate"])
def test_gateway_background_dispatch_returns_queued_then_completed_and_terminal_sse(
    gateway_http, kind
):
    client, headers, _service, _calls = gateway_http
    payload = {
        "profile": client.get("/profile", headers=headers).json(),
        "niche_wish": "Python documentation",
        "idea": "Python documentation explorer",
    }
    response = client.post(f"/{kind}", headers=headers, json=payload)
    assert response.status_code == 202
    assert response.json()["status"] == "queued"
    assert response.json()["result"] is None
    run_id = response.json()["run_id"]
    result = client.get(f"/runs/{run_id}", headers=headers).json()
    assert result["status"] == "completed"
    assert len(result["result"]["ideas"]) == (2 if kind == "discover" else 1)
    stream = client.get(f"/runs/{run_id}/events", headers=headers)
    assert stream.headers["content-type"].startswith("text/event-stream")
    assert stream.text.endswith("\n\n")
    events = []
    for block in stream.text.strip().split("\n\n"):
        name, data = block.splitlines()
        event = json.loads(data.removeprefix("data: "))
        assert name == f"event: {event['event']}"
        assert event["run_id"] == run_id
        events.append(event)
    assert events[0]["event"] == "queued"
    assert events[-1]["event"] == "completed"
    assert events[-1]["result"] == result["result"]
    assert client.get(f"/runs/{run_id}").status_code == 401
    other = client.post(
        "/auth/register",
        json={"email": "other-workflow@example.com", "password": "correct horse"},
    ).json()
    other_headers = {"Authorization": f"Bearer {other['token']}"}
    for suffix in ("", "/events"):
        assert (
            client.get(f"/runs/{run_id}{suffix}", headers=other_headers).status_code
            == 403
        )
    client.put(
        "/profile",
        headers=headers,
        json={"hours_per_week": 8, "weeks_available": 4, "team_size": 1},
    )
    for suffix in ("", "/events"):
        assert client.get(f"/runs/{run_id}{suffix}", headers=headers).status_code == 409


@pytest.mark.parametrize("kind", ["discover", "validate"])
@pytest.mark.parametrize("query", [None, "", "   "])
def test_missing_query_rejected_without_scheduling(
    gateway_http, monkeypatch, kind, query
):
    client, headers, service, calls = gateway_http
    scheduled = []

    async def unexpected_execution(*args):
        scheduled.append(args)

    monkeypatch.setattr(service, "execute_run", unexpected_execution)
    response = client.post(
        f"/{kind}",
        headers=headers,
        json={
            "profile": client.get("/profile", headers=headers).json(),
            "niche_wish": query,
        },
    )
    assert response.status_code == 422
    assert response.json()["detail"]["code"] == "workflow_input_required"
    assert not scheduled and not calls and not service.repository.runs


@pytest.mark.parametrize(
    "failure",
    ["timeout", "bad_json", "wrong_run", "no_terminal", "failed", "malformed_result"],
)
def test_gateway_dependency_failure_is_terminal_and_redacts_exception(
    gateway_http, monkeypatch, failure
):
    client, headers, _service, _calls = gateway_http
    secret = "sk-private-provider-token"

    def handle(request):
        if failure == "timeout":
            raise httpx.ReadTimeout(secret, request=request)
        run_id = json.loads(request.content)["run_id"]
        if failure == "bad_json":
            return httpx.Response(200, text=secret)
        if failure == "malformed_result":
            return httpx.Response(
                200,
                json={
                    "event": "completed",
                    "run_id": run_id,
                    "result": {"ideas": [{"verdict": "GO"}]},
                },
            )
        event = {
            "run_id": "wrong" if failure == "wrong_run" else run_id,
            "event": "failed" if failure == "failed" else "retrieving",
            "step_id": 1,
            "status": "failed" if failure == "failed" else "running",
            "agent": "M3",
            "cost_usd": 0,
            "message": "Dependency unavailable",
        }
        return httpx.Response(200, text=json.dumps(event) + "\n")

    monkeypatch.setattr(
        httpx,
        "AsyncClient",
        lambda *args, **kwargs: ORIGINAL_ASYNC_CLIENT(
            *args, **{**kwargs, "transport": httpx.MockTransport(handle)}
        ),
    )
    response = client.post(
        "/validate",
        headers=headers,
        json={
            "profile": client.get("/profile", headers=headers).json(),
            "idea": "Python documentation explorer",
        },
    )
    assert response.status_code == 202
    run_id = response.json()["run_id"]
    result = client.get(f"/runs/{run_id}", headers=headers)
    assert result.json()["status"] == "failed"
    assert result.json()["result"] is None
    assert result.json()["error"]
    stream = client.get(f"/runs/{run_id}/events", headers=headers)
    assert "event: failed\n" in stream.text
    assert secret not in result.text + stream.text


@pytest.fixture
def service_apps(monkeypatch):
    # Service entrypoints add to sys.path; restore it with the other test globals.
    monkeypatch.setattr(sys, "path", sys.path.copy())
    # Container entrypoints import shared.schemas; use one schema identity in
    # this shared interpreter while still exercising the actual HTTP endpoints.
    monkeypatch.setitem(
        sys.modules,
        "shared.schemas",
        importlib.import_module("services.shared.schemas"),
    )
    return {
        name: importlib.import_module(module).app
        for name, module in {
            "m3": "services.m3-orchestrator.main",
            "m6": "services.m6-knowledge-base.main",
            "m8": "services.m8-idea-gen.main",
            "m9": "services.m9-scorers.main",
            "m11": "services.m11_verdict.main",
        }.items()
    }


@pytest.mark.parametrize("kind", ["discover", "validate"])
@pytest.mark.parametrize("with_evidence", [True, False])
def test_actual_service_endpoints_execute_with_test_only_kb(
    service_apps, gateway_http, monkeypatch, tmp_path, kind, with_evidence
):
    """The JSONL fixture is temporary; no production card file is touched."""
    if with_evidence:
        cards = [
            {
                "id": f"test-{i}",
                "name": "Test documentation excerpt",
                "summary": "Test only",
                "problem": "Test retrieval",
                "customer": "Test reader",
                "source": "Test fixture",
                "url": f"https://docs.python.org/3/tutorial/{i}.html",
                "text": f"Python documentation describes modules and functions. Test excerpt {i}.",
            }
            for i in range(3)
        ]
        path = tmp_path / "test-cards.jsonl"
        path.write_text("\n".join(json.dumps(card) for card in cards), encoding="utf-8")
        monkeypatch.setenv("KB_CARDS_PATH", str(path))
    else:
        monkeypatch.delenv("KB_CARDS_PATH", raising=False)
    for name in service_apps:
        monkeypatch.setenv(f"{name.upper()}_URL", f"http://{name}")
    calls = []

    async def handle(request):
        calls.append(request.url.host)
        transport = httpx.ASGITransport(app=service_apps[request.url.host])
        return await transport.handle_async_request(request)

    monkeypatch.setattr(
        httpx,
        "AsyncClient",
        lambda *args, **kwargs: ORIGINAL_ASYNC_CLIENT(
            *args, **{**kwargs, "transport": httpx.MockTransport(handle)}
        ),
    )
    client, headers, _service, _ = gateway_http
    response = client.post(
        f"/{kind}",
        headers=headers,
        json={
            "profile": client.get("/profile", headers=headers).json(),
            "niche_wish": "Python documentation",
            "idea": "Python documentation explorer",
        },
    )
    assert response.status_code == 202
    assert response.json()["status"] == "queued"
    run_id = response.json()["run_id"]
    completed = client.get(f"/runs/{run_id}", headers=headers).json()
    assert completed["status"] == "completed", completed
    result = completed["result"]
    stream = client.get(f"/runs/{run_id}/events", headers=headers)
    assert "event: completed\n" in stream.text
    assert bool(result["evidence"]) == with_evidence
    assert "m3" in calls and "m6" in calls and "m11" in calls
    assert ("m8" in calls) == (kind == "discover" and with_evidence)
    assert ("m9" in calls) == with_evidence
    for idea in result["ideas"]:
        verdict = idea["verdict"]
        assert verdict["verdict"] == "INSUFFICIENT EVIDENCE"
        assert {score["dimension"] for score in verdict["scores"]} == set(
            DIMENSION_NAMES
        )
        assert verdict["run_id"] == run_id
        if with_evidence:
            assert all(
                not score["evidence_ids"] and score["confidence"] == 0
                for score in verdict["scores"]
            )
            assert all(
                score["model"] == "evidence-rubric-v1" for score in verdict["scores"]
            )


@pytest.mark.parametrize("failure", ["unknown_candidate", "unknown_objection", "fabricated_quote", "missing_review", "round_limit"])
def test_discover_rejects_unverifiable_debate_before_scoring(failure):
    calls = []
    def override(request, body):
        if request.url.path != "/generate":
            return None
        item = body["evidence"][0]
        idea = {"title": "Python idea", "summary": "Python idea", "evidence_ids": [item["evidence_id"]]}
        review = {"title": idea["title"], "gaps": [], "objections": [{"evidence_id": item["evidence_id"], "quote": item["quote"]}]}
        result = {"ideas": [idea], "rounds": 1, "reviews": [review]}
        if failure == "unknown_candidate":
            idea["evidence_ids"] = ["missing"]
        elif failure == "unknown_objection":
            review["objections"][0]["evidence_id"] = "missing"
        elif failure == "fabricated_quote":
            review["objections"][0]["quote"] = "fabricated source statement"
        elif failure == "missing_review":
            result["reviews"] = []
        else:
            result["rounds"] = 4
        return httpx.Response(200, json=result)
    with pytest.raises(ValueError):
        collect(downstream_handler(calls, override=override), "discover")
    assert not any(path in ("/score", "/verdict") for path, _ in calls)


def test_discover_streams_debate_review():
    events = collect(downstream_handler([]), "discover")
    review = next(event for event in events if event["event"] == "debate")
    assert review["agent"] == "M3/M8"
    assert review["message"] == "M8 selected lexical excerpt leads; M3 validated citations and exact text"
    assert review["rounds"] == 1
    assert len(review["reviews"]) == 2
    assert any("human assessment" in item for item in events[-1]["result"]["limitations"])
