from services.agentic.ops import (
    PromptRegistry,
    PromptVersion,
    TraceStore,
    check_budget,
    drift_report,
)
from services.shared.schemas import AgentTraceEvent


def test_trace_store_summarizes_cost_latency_cache_and_rubric() -> None:
    store = TraceStore()
    store.record(
        AgentTraceEvent(
            run_id="run-1",
            step_id=1,
            agent="scout",
            kind="tool_call",
            cost_usd=0.2,
            latency_ms=100,
            cache_hit=True,
            rubric_version="r1",
        )
    )
    store.record(
        AgentTraceEvent(
            run_id="run-1",
            step_id=2,
            agent="judge",
            kind="decision",
            tokens_in=10,
            tokens_out=5,
            cost_usd=0.3,
            latency_ms=200,
            retries=1,
            rubric_version="r1",
        )
    )
    assert store.summary("run-1") == {
        "events": 2,
        "steps": 2,
        "tokens_in": 10,
        "tokens_out": 5,
        "cost_usd": 0.5,
        "latency_ms": 150,
        "latency_samples": 2,
        "cache_hits": 1,
        "retries": 1,
        "rubric_versions": ["r1"],
        "errors": 0,
    }


def test_budget_decision_pauses_then_allows_explicit_approval() -> None:
    paused = check_budget(0.9, 0.2, 1.0)
    approved = check_budget(0.9, 0.2, 1.0, approved=True)
    assert paused.paused is True and paused.allowed is False
    assert approved.allowed is True and approved.paused is False


def test_prompt_registry_versions_are_retrievable_and_sorted() -> None:
    registry = PromptRegistry()
    registry.register(PromptVersion("judge", "v2", "Judge {idea}", "rubric-v2"))
    registry.register(PromptVersion("judge", "v1", "Judge {idea}", "rubric-v1"))
    assert registry.get("judge", "v1").rubric_version == "rubric-v1"
    assert [item.version for item in registry.list()] == ["v1", "v2"]


def test_drift_report_is_deterministic() -> None:
    report = drift_report(
        [{"score": 70.0, "latency_ms": 100.0}, {"score": 72.0, "latency_ms": 120.0}],
        [{"score": 75.0, "latency_ms": 150.0}],
    )
    assert report["metrics"]["score"]["baseline_mean"] == 71.0
    assert report["metrics"]["score"]["current_mean"] == 75.0
    assert report["metrics"]["latency_ms"]["absolute_delta"] == 40.0
