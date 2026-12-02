from services.agentic.orchestrator import WorkflowContext, run_with_retry, selective_rerun


def test_retry_trace_and_selective_rerun_are_replayable() -> None:
    context = WorkflowContext[str](run_id="replay-1", budget_usd=1.0)
    attempts = iter((TimeoutError(), "done"))

    def operation() -> str:
        outcome = next(attempts)
        if isinstance(outcome, Exception):
            raise outcome
        return outcome

    assert run_with_retry(operation, context, max_retries=1, cost_usd=0.1) == "done"
    assert context.attempts == 2
    assert context.events == [
        {
            "event": "retry",
            "run_id": "replay-1",
            "status": "queued",
            "message": "step timed out",
            "attempt": 1,
        }
    ]
    assert selective_rerun(context, {"demand_pain"}) == {"demand_pain"}
