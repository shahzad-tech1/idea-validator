"""M3 emits metadata-only M13 traces without depending on M13 availability."""

import asyncio
import importlib
import json
import logging

import httpx
import pytest
from fastapi.testclient import TestClient

from services.shared.schemas import TraceRecord

ORIGINAL_ASYNC_CLIENT = httpx.AsyncClient
SECRET = "private-user-input-and-provider-secret"


@pytest.fixture
def orchestrator():
    return importlib.import_module("services.m3-orchestrator.main")


def run_workflow(monkeypatch, orchestrator, handler, *, fail=False):
    events = [
        {"event": "retrieving", "run_id": "live-run", "step_id": 1,
         "agent": "M6", "status": "running", "message": SECRET},
        {"event": "scoring", "run_id": "live-run", "step_id": 2,
         "agent": "M9", "status": "running", "message": SECRET},
    ]
    if not fail:
        events.append(
            {"event": "completed", "run_id": "live-run", "step_id": 3,
             "agent": "M3", "status": "completed", "result": {"idea": SECRET}}
        )

    async def workflow(run_id, kind, request, client, **_):
        assert request.idea == SECRET
        for event in events:
            yield event
        if fail:
            raise RuntimeError(SECRET)

    monkeypatch.setattr(orchestrator, "execute_workflow", workflow)
    monkeypatch.setattr(
        httpx, "AsyncClient",
        lambda *args, **kwargs: ORIGINAL_ASYNC_CLIENT(
            *args, **{**kwargs, "transport": httpx.MockTransport(handler)}
        ),
    )
    with TestClient(orchestrator.app) as client:
        response = client.post("/execute", json={
            "run_id": "live-run", "kind": "validate",
            "request": {
                "idea": SECRET,
                "profile": {"user_id": SECRET, "hours_per_week": 10,
                            "weeks_available": 8, "team_size": 1, "profile_version": 1},
            },
        })
    assert response.status_code == 200
    streamed = [json.loads(line) for line in response.text.splitlines()]
    assert streamed[:len(events)] == events
    return streamed


@pytest.mark.parametrize("configured", [False, True])
@pytest.mark.parametrize("fail", [False, True])
def test_each_event_forwards_valid_safe_metadata(
    monkeypatch, orchestrator, configured, fail, caplog,
):
    if configured:
        monkeypatch.setenv("M13_URL", "http://trace-service:9013/")
    else:
        monkeypatch.delenv("M13_URL", raising=False)
    base = "http://trace-service:9013" if configured else "http://m13-agenticops:8013"
    traces = []

    def handle(request):
        assert str(request.url) == base + "/trace"
        assert set(request.extensions["timeout"].values()) == {0.5}
        assert SECRET not in request.content.decode()
        body = json.loads(request.content)
        TraceRecord.model_validate(body)
        traces.append(body)
        return httpx.Response(200, json={"recorded": True})

    streamed = run_workflow(monkeypatch, orchestrator, handle, fail=fail)
    assert len(traces) == len(streamed) == 3
    for trace, event in zip(traces, streamed, strict=True):
        assert (trace["run_id"], trace["step_id"], trace["agent"]) == (
            event["run_id"], event["step_id"], event["agent"],
        )
        assert trace["kind"] == "decision"
        assert trace["output"] == {
            "event": event["event"], "status": event["status"],
            "usage_basis": "not_reported",
            "latency_for_step": event["step_id"] - 1 if event["step_id"] > 1 else None,
            "error_kind": "RuntimeError" if event["status"] == "failed" else None,
        }
        assert trace["input"] is None
        assert trace["tokens_in"] is trace["tokens_out"] is trace["cost_usd"] is None
        assert (trace["latency_ms"] is None) == (event["step_id"] == 1)
        assert trace["error"] == ("Workflow dependency error" if event["status"] == "failed" else None)
    assert streamed[-1]["status"] == ("failed" if fail else "completed")
    assert streamed[-1]["step_id"] == 3
    assert SECRET not in caplog.text


@pytest.mark.parametrize("outage", ["connection", "http_error", "timeout", "stall"])
@pytest.mark.parametrize("fail", [False, True])
def test_m13_outage_is_bounded_logged_and_preserves_workflow(
    monkeypatch, orchestrator, caplog, outage, fail,
):
    attempts = []
    monkeypatch.setattr(orchestrator, "TRACE_TIMEOUT_SECONDS", 0.01)

    async def handle(request):
        attempts.append(json.loads(request.content))
        if outage == "connection":
            raise httpx.ConnectError(SECRET, request=request)
        if outage == "timeout":
            raise httpx.ReadTimeout(SECRET, request=request)
        if outage == "stall":
            await asyncio.sleep(10)
            pytest.fail("Total trace deadline was not enforced")
        return httpx.Response(503, text=SECRET)

    with caplog.at_level(logging.WARNING, logger=orchestrator.__name__):
        streamed = run_workflow(monkeypatch, orchestrator, handle, fail=fail)
    assert len(attempts) == len(streamed) == 3
    assert streamed[-1]["status"] == ("failed" if fail else "completed")
    assert attempts[-1]["output"]["status"] == streamed[-1]["status"]
    assert caplog.text.count("M13 trace delivery failed") == 3
    assert SECRET not in caplog.text
    if fail:
        assert SECRET not in json.dumps(streamed[-1])


def test_stage_interval_records_real_elapsed_time(monkeypatch, orchestrator):
    traces = []
    async def workflow(run_id, kind, request, client, **_):
        yield {"event": "retrieving", "run_id": run_id, "step_id": 1, "agent": "M6", "status": "running"}
        await asyncio.sleep(0.04)
        yield {"event": "completed", "run_id": run_id, "step_id": 2, "agent": "M3", "status": "completed"}

    def handle(request):
        traces.append(json.loads(request.content))
        return httpx.Response(200)

    monkeypatch.setattr(orchestrator, "execute_workflow", workflow)
    monkeypatch.setattr(httpx, "AsyncClient", lambda *a, **kw: ORIGINAL_ASYNC_CLIENT(transport=httpx.MockTransport(handle)))
    with TestClient(orchestrator.app) as client:
        response = client.post("/execute", json={"run_id": "timed", "kind": "validate", "request": {"idea": "test", "profile": {"user_id": "u", "hours_per_week": 1, "weeks_available": 1, "team_size": 1, "profile_version": 1}}})
    assert response.status_code == 200
    assert traces[0]["latency_ms"] is None
    assert traces[1]["latency_ms"] >= 35
    assert traces[1]["output"]["latency_for_step"] == 1
