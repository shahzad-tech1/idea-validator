"""M8: Ideator, Gap Analyst and Skeptic debate roles; no LLM configured."""

from fastapi import HTTPException

from services.agentic.contracts import (
    IdeateRequest,
    IdeateResponse,
    ReviewRequest,
    ReviewResponse,
)
from services.agentic.debate_agents import ideate, review
from services.shared.app_factory import create_app
from services.workflow_providers import (
    GenerateRequest,
    GenerateResponse,
    generate_ideas,
)

app = create_app("M8 Idea Generator", version="0.2.0")


@app.post("/ideate", response_model=IdeateResponse)
def ideate_route(request: IdeateRequest) -> IdeateResponse:
    """Ideator: one evidence-anchored candidate per M7 niche (max five)."""
    try:
        return ideate(request)
    except ValueError as error:
        raise HTTPException(422, str(error)) from error


@app.post("/review", response_model=ReviewResponse)
def review_route(request: ReviewRequest) -> ReviewResponse:
    """One debate round: Gap Analyst gaps, Skeptic objections, Ideator rebuttals."""
    try:
        return review(request)
    except ValueError as error:
        raise HTTPException(422, str(error)) from error


@app.post("/generate", response_model=GenerateResponse)
def generate(request: GenerateRequest) -> GenerateResponse:
    """Legacy single-call generator retained for existing clients."""
    try:
        return generate_ideas(request)
    except ValueError as error:
        raise HTTPException(422, str(error)) from error


@app.get("/")
async def root():
    return {"module": "M8", "description": "Ideator / Gap Analyst / Skeptic"}
