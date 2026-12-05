import pytest

from services.agentic.debate import CandidateIdea, debate
from services.agentic.orchestrator import (
    BudgetPaused,
    RunState,
    WorkflowContext,
    require_budget,
    run_with_retry,
    selective_rerun,
)


def test_budget_pause_and_explicit_resume() -> None:
    context = WorkflowContext[None](run_id="run-1", budget_usd=1.0, spend_usd=0.9)
    with pytest.raises(BudgetPaused):
        require_budget(context, 0.2)
    assert context.state is RunState.PAUSED_BUDGET
    require_budget(context, 0.2, approved=True)


def test_timeout_retries_are_bounded() -> None:
    context = WorkflowContext[None](run_id="run-2")
    attempts = 0

    def flaky() -> str:
        nonlocal attempts
        attempts += 1
        if attempts < 3:
            raise TimeoutError
        return "ok"

    assert run_with_retry(flaky, context) == "ok"
    assert context.attempts == 3


def test_debate_drops_evidence_free_and_skeptic_defeated_ideas() -> None:
    ideas = [
        CandidateIdea("supported", "summary", ("e1",)),
        CandidateIdea("unsupported", "summary", ()),
    ]
    result = debate(ideas, lambda idea: idea.title == "supported")
    assert [idea.title for idea in result.accepted] == ["supported"]
    assert [idea.title for idea in result.dropped] == ["unsupported"]
    assert result.rounds <= 3


def test_selective_rerun_only_marks_changed_components() -> None:
    context = WorkflowContext[None](run_id="run-3")
    assert selective_rerun(context, {"competition", "rubric"}) == {
        "competition",
        "rubric",
    }
