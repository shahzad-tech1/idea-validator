"""M12 — Critic & Guardrails: claim verification, score checks, input rails, budget gate."""

from fastapi import HTTPException

from services.agentic.contracts import (
    BudgetDecision,
    BudgetRequest,
    CritiqueRequest,
    CritiqueResponse,
    ScoreCheckRequest,
    ScoreCheckResponse,
)
from services.agentic.critic import check_scores, critique, decide_budget
from services.agentic.guardrails import inspect_untrusted_text
from services.shared.app_factory import create_app
from services.shared.schemas import GuardrailRequest, GuardrailResponse
from services.workflow_providers import relevance_tokens

app = create_app("M12 Guardrails", version="0.2.0")


@app.post("/check", response_model=GuardrailResponse)
async def check(request: GuardrailRequest) -> GuardrailResponse:
    """Input rail: reject instruction-like text; require citations and topical overlap with context."""
    inspected = inspect_untrusted_text(request.claim)
    if not inspected.supported:
        return GuardrailResponse(supported=False, reason=inspected.reason,
                                 blocked_injection=inspected.blocked_injection)
    if not request.evidence_ids:
        return GuardrailResponse(supported=False, reason="claim has no evidence IDs")
    if request.context and not relevance_tokens(request.claim) & relevance_tokens(request.context):
        return GuardrailResponse(supported=False, reason="claim does not overlap the supplied evidence context")
    return GuardrailResponse(supported=True)


@app.post("/critique", response_model=CritiqueResponse)
def critique_route(request: CritiqueRequest) -> CritiqueResponse:
    """Critic: accept debate claims only with verbatim, relevant, on-cue evidence."""
    return critique(request)


@app.post("/check-scores", response_model=ScoreCheckResponse)
def check_scores_route(request: ScoreCheckRequest) -> ScoreCheckResponse:
    """Force abstention on scores whose citations do not resolve to retrieved evidence."""
    return check_scores(request)


@app.post("/budget", response_model=BudgetDecision)
def budget(request: BudgetRequest) -> BudgetDecision:
    """Budget gate: deny over hard limits, pause above the auto-approval allowance."""
    try:
        return decide_budget(request)
    except ValueError as error:
        raise HTTPException(422, str(error)) from error


@app.get("/")
async def root():
    return {"module": "M12", "description": "Critic & Guardrails"}
