"""Model routing contracts using in-process HTTP fixtures only."""

import asyncio
import json

import httpx
import pytest

from services.agentic.execution import execute_workflow
from services.m11_verdict.engine import compute_verdict
from services.shared.schemas import (
    DIMENSION_NAMES,
    StudentProfile,
    VerdictInput,
    WorkflowRequest,
)

M9_RUBRIC = "evidence-rubric-v1"


@pytest.fixture(autouse=True)
def routing_environment(monkeypatch):
    monkeypatch.setenv("M10_URL", "http://m10")
    monkeypatch.delenv("M10_RUBRIC_VERSION", raising=False)
    for service in ("M6", "M9", "M11"):
        monkeypatch.setenv(f"{service}_URL", f"http://{service.lower()}")


def run_workflow(*, failure=None, returned_rubric=None, with_evidence=True):
    calls = []

    def handler(request):
        body = json.loads(request.content)
        calls.append((request.url.host, body, request.extensions["timeout"]))
        if request.url.host == "m6":
            evidence = [{
                "evidence_id": "e1", "card_id": "c1",
                "quote": "Python documentation describes modules.",
                "source": "Python documentation", "url": "https://docs.python.org/3/",
                "retrieved_at": "2026-12-04T00:00:00Z",
            }] if with_evidence else []
            return httpx.Response(200, json={
                "query": body["query"], "results": evidence, "total_found": len(evidence),
            })
        if request.url.host in {"m9", "m10"}:
            if request.url.host == "m10":
                if failure == "read_timeout":
                    raise httpx.ReadTimeout("fixture timeout", request=request)
                if failure == "http":
                    return httpx.Response(503)
                if failure == "schema":
                    return httpx.Response(200, json={"scores": "invalid"})
            rubric = returned_rubric if request.url.host == "m10" and returned_rubric else body["rubric"]
            return httpx.Response(200, json={"scores": [{
                "dimension": name, "score": 0, "confidence": 0, "evidence_ids": [],
                "reason": "Abstained pending assessed evidence", "rubric_version": rubric,
                "model": "fixture-provider",
            } for name in DIMENSION_NAMES]})
        if request.url.host == "m11":
            return httpx.Response(200, json=compute_verdict(
                VerdictInput.model_validate(body)
            ).model_dump(mode="json"))
        pytest.fail(f"Unexpected request: {request.url}")

    async def collect():
        payload = WorkflowRequest(
            profile=StudentProfile(user_id="routing-user", hours_per_week=8,
                                   weeks_available=6, team_size=1, profile_version=1),
            idea="Python documentation explorer",
        )
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
            return [event async for event in execute_workflow("routing-run", "validate", payload, client)]

    return asyncio.run(collect()), calls


@pytest.mark.parametrize("configured_rubric", [None, "rubric-v1"])
def test_m10_rubric_continues_through_scores_and_verdict(monkeypatch, configured_rubric):
    if configured_rubric:
        monkeypatch.setenv("M10_RUBRIC_VERSION", configured_rubric)
    expected = configured_rubric or M9_RUBRIC
    events, calls = run_workflow()
    assert [host for host, _, _ in calls] == ["m6", "m10", "m11"]
    assert calls[1][1]["rubric"] == calls[2][1]["rubric_version"] == expected
    verdict = events[-1]["result"]["ideas"][0]["verdict"]
    assert verdict["rubric_version"] == expected
    assert all(score["rubric_version"] == expected for score in verdict["scores"])
    assert all(score["confidence"] == 0 and not score["evidence_ids"] for score in verdict["scores"])
    assert verdict["verdict"] == "INSUFFICIENT EVIDENCE"
    limitations = " ".join(events[-1]["result"]["limitations"])
    assert "M10 was used" in limitations
    assert "no fine-tuned model was invoked" not in limitations
    assert "provenance" in limitations


@pytest.mark.parametrize("failure", ["http", "schema", "read_timeout"])
def test_m10_failure_uses_original_m9_rubric_without_duplicate_inference(monkeypatch, failure):
    monkeypatch.setenv("M10_RUBRIC_VERSION", "rubric-v1")
    events, calls = run_workflow(failure=failure)
    assert [host for host, _, _ in calls] == ["m6", "m10", "m9", "m11"]
    assert calls[1][1]["rubric"] == "rubric-v1"
    assert set(calls[1][2].values()) == {60}
    assert set(calls[0][2].values()) == {20}
    assert calls[2][1]["rubric"] == calls[3][1]["rubric_version"] == M9_RUBRIC
    verdict = events[-1]["result"]["ideas"][0]["verdict"]
    assert all(score["rubric_version"] == M9_RUBRIC for score in verdict["scores"])
    assert any(event["event"] == "scoring_fallback" for event in events)
    assert not any("M10 was used" in text for text in events[-1]["result"]["limitations"])


def test_unexpected_m10_rubric_uses_fallback(monkeypatch):
    monkeypatch.setenv("M10_RUBRIC_VERSION", "rubric-v1")
    events, calls = run_workflow(returned_rubric=M9_RUBRIC)
    assert [host for host, _, _ in calls] == ["m6", "m10", "m9", "m11"]
    assert any(event["event"] == "scoring_fallback" for event in events)
    assert calls[-1][1]["rubric_version"] == M9_RUBRIC


def test_no_evidence_preserves_abstention_without_calling_m10(monkeypatch):
    monkeypatch.setenv("M10_RUBRIC_VERSION", "rubric-v1")
    events, calls = run_workflow(with_evidence=False)
    assert [host for host, _, _ in calls] == ["m6", "m11"]
    assert calls[-1][1]["rubric_version"] == M9_RUBRIC
    assert events[-1]["result"]["ideas"][0]["verdict"]["verdict"] == "INSUFFICIENT EVIDENCE"
    assert not any("M10 was used" in text for text in events[-1]["result"]["limitations"])


def test_m9_route_ignores_m10_rubric_when_m10_is_not_configured(monkeypatch):
    monkeypatch.delenv("M10_URL")
    monkeypatch.setenv("M10_RUBRIC_VERSION", "rubric-v1")
    events, calls = run_workflow()
    assert [host for host, _, _ in calls] == ["m6", "m9", "m11"]
    assert calls[1][1]["rubric"] == calls[2][1]["rubric_version"] == M9_RUBRIC
    assert "M10 is not configured" in events[-1]["result"]["limitations"][0]
