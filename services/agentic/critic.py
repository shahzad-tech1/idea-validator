"""M12 critic: evidence verification for debate claims and scorer output, plus the budget gate."""

from __future__ import annotations

import os

from services.agentic.contracts import (
    BudgetDecision,
    BudgetRequest,
    ClaimRuling,
    CritiqueRequest,
    CritiqueResponse,
    ScoreCheckRequest,
    ScoreCheckResponse,
)
from services.agentic.cues import (
    ALTERNATIVE,
    BARRIER,
    DISSATISFIED,
    GAP,
    LEGAL,
    PAIN,
    PLATFORM,
    PRIVACY,
    SAFETY,
    VALUE,
)
from services.agentic.guardrails import inspect_untrusted_text
from services.workflow_providers import relevance_tokens

METHOD = "m12-evidence-critic-v1"
KIND_CUES = {
    "gap": (GAP, PAIN, DISSATISFIED),
    "objection": (ALTERNATIVE, LEGAL, PRIVACY, SAFETY, PLATFORM, BARRIER),
    "rebuttal": (DISSATISFIED, GAP, VALUE),
}


def critique(request: CritiqueRequest) -> CritiqueResponse:
    """Accept a claim only when its excerpt is verbatim, safe, relevant and on-cue."""
    evidence = {item.evidence_id: item for item in request.evidence}
    candidates = {candidate.candidate_id: candidate for candidate in request.candidates}
    rulings: list[ClaimRuling] = []
    accepted: set[str] = set()
    seen: set[tuple[str, str, str]] = set()

    def rule(claim_id: str, ok: bool, reason: str) -> None:
        rulings.append(ClaimRuling(claim_id=claim_id, accepted=ok, reason=reason))
        if ok:
            accepted.add(claim_id)

    # Objections precede rebuttals so a rebuttal can reference an accepted objection.
    order = {"gap": 0, "objection": 1, "rebuttal": 2}
    for claim in sorted(request.claims, key=lambda c: order[c.kind]):
        candidate = candidates.get(claim.candidate_id)
        source = evidence.get(claim.evidence_id)
        key = (claim.candidate_id, claim.kind, claim.evidence_id)
        if candidate is None:
            rule(claim.claim_id, False, "claim targets an unknown candidate")
        elif source is None:
            rule(claim.claim_id, False, "evidence ID was not retrieved in this run")
        elif not claim.quote.strip() or claim.quote not in source.quote:
            rule(claim.claim_id, False, "excerpt is not verbatim in the cited evidence")
        elif not inspect_untrusted_text(claim.quote).supported or not inspect_untrusted_text(claim.text).supported:
            rule(claim.claim_id, False, "claim or excerpt contains instruction-like text")
        elif key in seen:
            rule(claim.claim_id, False, "duplicate claim for this candidate and evidence")
        elif (claim.evidence_id not in candidate.evidence_ids
              and not relevance_tokens(candidate.title) & relevance_tokens(source.quote)):
            rule(claim.claim_id, False, "excerpt is unrelated to the candidate")
        elif not any(pattern.search(claim.quote) for pattern in KIND_CUES[claim.kind]):
            rule(claim.claim_id, False, f"excerpt does not support a {claim.kind}")
        elif claim.kind == "rebuttal" and claim.responds_to not in accepted:
            rule(claim.claim_id, False, "rebuttal does not answer an accepted objection")
        else:
            rule(claim.claim_id, True, "verbatim, relevant and on-cue excerpt")
        seen.add(key)
    by_id = {ruling.claim_id: ruling for ruling in rulings}
    return CritiqueResponse(rulings=[by_id[claim.claim_id] for claim in request.claims], method=METHOD)


def check_scores(request: ScoreCheckRequest) -> ScoreCheckResponse:
    """Force abstention on any non-abstaining score whose citations do not resolve."""
    known = {item.evidence_id for item in request.evidence}
    checked, rejected = [], []
    for score in request.scores:
        abstaining = score.confidence == 0 and not score.evidence_ids
        problem = None
        if not abstaining:
            if not score.evidence_ids:
                problem = "non-abstaining score cites no evidence"
            elif set(score.evidence_ids) - known:
                problem = "score cites evidence that was not retrieved"
            elif not inspect_untrusted_text(score.reason).supported:
                problem = "score rationale contains instruction-like text"
        if problem:
            rejected.append(ClaimRuling(claim_id=score.dimension, accepted=False, reason=problem))
            score = score.model_copy(update={"score": 0, "confidence": 0.0, "evidence_ids": [],
                                             "reason": f"Abstained by M12 critic: {problem}."})
        checked.append(score)
    return ScoreCheckResponse(scores=checked, rejected=rejected)


def budget_limits() -> dict[str, float | int]:
    return {
        "max_steps": int(os.getenv("BUDGET_MAX_STEPS", "60")),
        "max_pages": int(os.getenv("BUDGET_MAX_PAGES", "20")),
        "max_tokens": int(os.getenv("BUDGET_MAX_TOKENS", "200000")),
        "max_cost_usd": float(os.getenv("BUDGET_MAX_COST_USD", "1.0")),
        "auto_approve_pages": int(os.getenv("BUDGET_AUTO_APPROVE_PAGES", "0")),
        "auto_approve_cost_usd": float(os.getenv("BUDGET_AUTO_APPROVE_COST_USD", "0.0")),
    }


def decide_budget(request: BudgetRequest) -> BudgetDecision:
    """Hard limits deny; anything above the auto-approval allowance pauses for the user."""
    limits = budget_limits()
    forecast = request.forecast
    over = [name for name, value, limit in (
        ("steps", forecast.steps, limits["max_steps"]), ("pages", forecast.pages, limits["max_pages"]),
        ("tokens", forecast.estimated_tokens, limits["max_tokens"]),
        ("cost", forecast.estimated_cost_usd, limits["max_cost_usd"])) if value > limit]
    if over:
        return BudgetDecision(decision="deny", reason="forecast exceeds hard limit: " + ", ".join(over),
                              limits=limits)
    needs_approval = (forecast.pages > limits["auto_approve_pages"]
                      or forecast.estimated_cost_usd > limits["auto_approve_cost_usd"])
    if needs_approval and not request.approved:
        return BudgetDecision(decision="pause", reason=f"{forecast.operation} requires user approval",
                              limits=limits)
    return BudgetDecision(decision="allow", reason=("approved by user" if needs_approval
                                                    else "within auto-approval allowance"), limits=limits)
