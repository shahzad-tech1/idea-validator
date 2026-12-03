"""M8: rule-based evidence-scoped concept proposals; no LLM configured."""

from fastapi import HTTPException

from services.shared.app_factory import create_app
from services.workflow_providers import (
    GenerateRequest,
    GenerateResponse,
    generate_ideas,
)

app = create_app("M8 Idea Generator", version="0.1.0")


@app.post("/generate", response_model=GenerateResponse)
def generate(request: GenerateRequest) -> GenerateResponse:
    """Return scoped concepts using evidence-scoped-rules-v1; no LLM call."""
    try:
        return generate_ideas(request)
    except ValueError as error:
        raise HTTPException(422, str(error)) from error


@app.get("/")
async def root():
    return {"module": "M8", "description": "Rule-based evidence-scoped concepts"}
