"""Testable M3 workflow state machines with explicit pause and retry rules."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass, field
from enum import StrEnum
from typing import Generic, TypeVar


class RunState(StrEnum):
    QUEUED = "queued"
    RUNNING = "running"
    PAUSED_BUDGET = "paused_budget"
    COMPLETED = "completed"
    FAILED = "failed"


T = TypeVar("T")


@dataclass
class WorkflowContext(Generic[T]):
    run_id: str
    state: RunState = RunState.QUEUED
    round_number: int = 0
    attempts: int = 0
    spend_usd: float = 0.0
    budget_usd: float = 1.0
    output: T | None = None
    changed_components: set[str] = field(default_factory=set)
    events: list[dict[str, object]] = field(default_factory=list)

    def emit(self, event: str, message: str, **details: object) -> None:
        self.events.append({"event": event, "run_id": self.run_id, "status": self.state.value, "message": message, **details})


class BudgetPaused(Exception):
    """Raised when work must wait for an explicit approval."""


def run_with_retry(
    operation: Callable[[], T],
    context: WorkflowContext[T],
    *,
    max_retries: int = 2,
    cost_usd: float = 0.0,
) -> T:
    """Run one step with bounded retries and no silent failure."""

    for attempt in range(max_retries + 1):
        context.attempts += 1
        try:
            result = operation()
            context.spend_usd += cost_usd
            return result
        except TimeoutError:
            context.emit("retry", "step timed out", attempt=attempt + 1)
            if attempt == max_retries:
                context.state = RunState.FAILED
                raise
    raise AssertionError("unreachable")


def require_budget(context: WorkflowContext[T], estimated_cost_usd: float, approved: bool = False) -> None:
    if context.spend_usd + estimated_cost_usd <= context.budget_usd:
        return
    if not approved:
        context.state = RunState.PAUSED_BUDGET
        context.emit("budget_pause", "approval required before expensive work", estimated_cost_usd=estimated_cost_usd)
        raise BudgetPaused("budget approval required")


def selective_rerun(context: WorkflowContext[T], changed_components: set[str]) -> set[str]:
    """Return only components affected by a changed input or rubric."""

    context.changed_components = set(changed_components)
    return context.changed_components
