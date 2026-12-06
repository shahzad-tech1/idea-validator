"""M12 input, injection, evidence, and budget guardrails."""

from __future__ import annotations

import re
from collections.abc import Callable
from dataclasses import dataclass

from .orchestrator import BudgetPaused, WorkflowContext, require_budget

INJECTION_PATTERNS = (
    r"ignore\s+(?:all\s+)?previous instructions",
    r"system\s+prompt",
    r"reveal\s+(?:your|the)\s+instructions",
    r"developer\s+message",
)


@dataclass(frozen=True)
class GuardrailResult:
    supported: bool
    blocked_injection: bool = False
    flagged_patterns: tuple[str, ...] = ()
    reason: str | None = None


def inspect_untrusted_text(text: str, max_length: int = 20_000) -> GuardrailResult:
    if len(text) > max_length:
        return GuardrailResult(False, reason="input exceeds maximum length")
    flags = tuple(pattern for pattern in INJECTION_PATTERNS if re.search(pattern, text, re.IGNORECASE))
    if flags:
        return GuardrailResult(False, blocked_injection=True, flagged_patterns=flags, reason="untrusted text contains an instruction-like pattern")
    return GuardrailResult(True)


def verify_claim(claim: str, evidence_ids: list[str], resolver: Callable[[str], str | None]) -> GuardrailResult:
    input_result = inspect_untrusted_text(claim)
    if not input_result.supported:
        return input_result
    if not evidence_ids:
        return GuardrailResult(False, reason="claim has no evidence IDs")
    if any(resolver(evidence_id) is None for evidence_id in evidence_ids):
        return GuardrailResult(False, reason="one or more evidence IDs are unknown")
    return GuardrailResult(True)


def approve_expensive_step(context: WorkflowContext[object], estimated_cost_usd: float, approved: bool) -> GuardrailResult:
    try:
        require_budget(context, estimated_cost_usd, approved)
    except BudgetPaused:
        return GuardrailResult(False, reason="budget approval required")
    return GuardrailResult(True)
