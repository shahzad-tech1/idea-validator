"""M11 — Deterministic Verdict Engine (zero LLM calls)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

from services.m11_verdict.challenge import apply_challenge
from services.m11_verdict.engine import compute_verdict
from services.shared.app_factory import create_app
from services.shared.schemas import ChallengeEvaluation, VerdictInput, VerdictOutput

app = create_app("M11 Verdict Engine", version="0.1.0")


@app.post("/verdict", response_model=VerdictOutput)
async def verdict(payload: VerdictInput):
    """Compute deterministic GO/PIVOT/NO-GO verdict."""
    return compute_verdict(payload)


@app.post("/whatif", response_model=VerdictOutput)
async def whatif(payload: VerdictInput):
    """Return what-if suggestions for flipping verdict to GO."""
    return compute_verdict(payload, what_if=True)


@app.post("/challenge", response_model=VerdictOutput)
async def challenge(request: ChallengeEvaluation):
    objection = request.objection
    scores = apply_challenge(request.payload.scores, [
        {"dimension": objection.dimension, "evidence_ids": objection.evidence_ids, "accepted": True}
    ], previous_counts={objection.dimension: request.previous_count})
    return compute_verdict(request.payload.model_copy(update={"scores": scores}))


@app.get("/")
async def root():
    return {"module": "M11", "description": "Deterministic Verdict Engine"}
