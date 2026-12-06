"""M9 — Validation Scorers: four independently callable lanes."""

from fastapi import HTTPException

from services.agentic.contracts import LaneName, LaneResponse
from services.agentic.lane_scorers import AUTOMATED_RUBRIC_VERSION, score_lane
from services.shared.app_factory import create_app
from services.shared.schemas import ScoreRequest, ScoreResponse, StudentProfile
from services.workflow_providers import (
    ScoringIdea,
    safe_text,
    score_evidence,
    validate_evidence,
)

app = create_app("M9 Scorers", version="0.2.0")


@app.post("/score/lane/{lane}", response_model=LaneResponse)
def score_one_lane(lane: LaneName, payload: ScoreRequest) -> LaneResponse:
    """Score one lane's dimensions with automated rubric-v1 checks; abstain below three checks."""
    if payload.rubric != AUTOMATED_RUBRIC_VERSION:
        raise HTTPException(422, f"lane scorers implement {AUTOMATED_RUBRIC_VERSION}")
    try:
        idea = (ScoringIdea.model_validate(payload.idea) if isinstance(payload.idea, dict)
                else ScoringIdea(text=payload.idea))
        safe_text(idea.text)
        evidence = validate_evidence(payload.evidence)
        profile = idea.profile if isinstance(idea.profile, StudentProfile) else None
        return score_lane(lane, idea.text, profile, evidence)
    except ValueError as error:
        raise HTTPException(422, str(error)) from error


@app.post("/score", response_model=ScoreResponse)
def score(payload: ScoreRequest) -> ScoreResponse:
    """Legacy transparent rubric; abstains on every dimension."""
    try:
        return score_evidence(payload)
    except ValueError as error:
        raise HTTPException(422, str(error)) from error


@app.get("/")
async def root():
    return {"module": "M9", "description": "Validation Scorers"}
