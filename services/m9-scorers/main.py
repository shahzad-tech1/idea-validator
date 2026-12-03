"""M9 — Validation Scorers (4 parallel scorers)."""

from fastapi import HTTPException

from services.shared.app_factory import create_app
from services.shared.schemas import ScoreRequest, ScoreResponse
from services.workflow_providers import score_evidence

app = create_app("M9 Scorers", version="0.1.0")


@app.post("/score", response_model=ScoreResponse)
def score(payload: ScoreRequest) -> ScoreResponse:
    """Transparent four-lane evidence rubric; no evidence yields abstention."""
    try:
        return score_evidence(payload)
    except ValueError as error:
        raise HTTPException(422, str(error)) from error


@app.get("/")
async def root():
    return {"module": "M9", "description": "Validation Scorers"}
