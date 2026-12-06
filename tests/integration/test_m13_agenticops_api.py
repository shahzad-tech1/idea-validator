import importlib.util
from pathlib import Path

from fastapi.testclient import TestClient


def _client() -> TestClient:
    import os

    os.environ["M13_TRACE_DB_PATH"] = ":memory:"
    path = Path("services/m13-agenticops/main.py")
    spec = importlib.util.spec_from_file_location("m13_main", path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return TestClient(module.app)


def test_trace_budget_registry_drift_and_dashboard_api() -> None:
    client = _client()
    event = {
        "run_id": "api-run",
        "step_id": 1,
        "agent": "scout",
        "kind": "tool_call",
        "tool": "search",
        "input": {"query": "ignored by dashboard"},
        "output": {"raw": "ignored by dashboard"},
        "tokens_in": 10,
        "tokens_out": 5,
        "cost_usd": 0.25,
        "latency_ms": 120,
        "cache_hit": True,
        "rubric_version": "rubric-v1",
    }
    recorded = client.post("/trace", json=event)
    assert recorded.status_code == 200
    trace = client.get("/runs/api-run/trace").json()
    assert trace["summary"]["cost_usd"] == 0.25
    assert trace["events"][0]["rubric_version"] == "rubric-v1"

    dashboard = client.get("/dashboard").json()
    assert dashboard["spend_usd"]["total"] == 0.25
    assert dashboard["cache_hit_rate"] == 1.0
    assert "raw" not in str(dashboard)

    budget = client.post(
        "/budget/check",
        json={"spend_usd": 0.9, "estimated_cost_usd": 0.2, "budget_usd": 1.0},
    ).json()
    assert budget["paused"] is True
    registered = client.post(
        "/registry/prompts",
        json={
            "key": "judge",
            "version": "v1",
            "template": "Judge {idea}",
            "rubric_version": "rubric-v1",
        },
    )
    assert registered.status_code == 200
    assert client.get("/registry/prompts").json()["prompts"][0]["key"] == "judge"
    drift = client.post(
        "/drift", json={"baseline": [{"score": 70}], "current": [{"score": 75}]}
    ).json()
    assert drift["metrics"]["score"]["absolute_delta"] == 5


def test_missing_usage_and_latency_are_not_fabricated(tmp_path, monkeypatch):
    import importlib

    from services.agentic.ops import SQLiteTraceStore

    module = importlib.import_module("services.m13-agenticops.main")
    monkeypatch.setattr(module, "store", SQLiteTraceStore(str(tmp_path / "traces.sqlite")))
    client = TestClient(module.app)
    base = {"run_id": "observed", "agent": "M3", "kind": "decision"}
    client.post("/trace", json={**base, "step_id": 1, "output": {"usage_basis": "not_reported"}}).raise_for_status()
    client.post("/trace", json={**base, "step_id": 3, "latency_ms": 0, "cost_usd": 0, "output": {"usage_basis": "no_paid_call_reported; token_and_cost_defaults"}}).raise_for_status()
    initial = client.get("/dashboard").json()
    assert initial["spend_usd"]["total"] is None
    assert initial["latency_ms"]["average"] is None
    client.post("/trace", json={**base, "step_id": 2, "latency_ms": 0, "error": "dependency error"}).raise_for_status()
    result = client.get("/runs/observed/trace").json()
    assert result["summary"]["latency_ms"] == 0
    assert result["summary"]["latency_samples"] == 1
    assert result["summary"]["cost_usd"] is None
    dashboard = client.get("/dashboard").json()
    assert dashboard["latency_ms"] == {"average": 0, "max": 0, "samples": 1}
    assert dashboard["errors"]["events"] == 1
