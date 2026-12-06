"""M12 — Critic & Guardrails (claim check, injection defense, budget gate)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from shared.app_factory import create_app
from shared.schemas import GuardrailRequest, GuardrailResponse

app = create_app("M12 Guardrails", version="0.1.0")


@app.post("/check", response_model=GuardrailResponse)
async def check(request: GuardrailRequest):
    """Validate claim against evidence IDs and strip injection patterns."""
    # TODO: implement claim-to-evidence verification + injection sanitizer
    return GuardrailResponse(supported=False, reason="Not yet implemented")


@app.get("/")
async def root():
    return {"module": "M12", "description": "Critic & Guardrails"}
