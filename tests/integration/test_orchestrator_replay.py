import pytest

from services.agentic.orchestrator import (
    BudgetPaused,
    RunState,
    WorkflowContext,
    require_budget,
    run_with_retry,
    selective_rerun,
)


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


def test_exhausted_timeout_replay_fails_deterministically() -> None:
    context = WorkflowContext[str](run_id="timeout-1")
    with pytest.raises(TimeoutError):
        run_with_retry(
            lambda: (_ for _ in ()).throw(TimeoutError()), context, max_retries=1
        )
    assert context.state == RunState.FAILED
    assert context.attempts == 2
    assert [event["attempt"] for event in context.events] == [1, 2]


def test_budget_pause_can_resume_after_explicit_approval() -> None:
    context = WorkflowContext[str](run_id="budget-1", budget_usd=0.1, spend_usd=0.1)
    with pytest.raises(BudgetPaused):
        require_budget(context, 0.2)
    assert context.state == RunState.PAUSED_BUDGET
    require_budget(context, 0.2, approved=True)
