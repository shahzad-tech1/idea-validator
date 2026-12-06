"""M7 — Niche & Trend Analyst: term clusters, monthly series and gap features."""

from fastapi import HTTPException

from services.agentic.contracts import AnalyzeRequest, AnalyzeResponse
from services.agentic.niche_analyst import analyze
from services.shared.app_factory import create_app

app = create_app("M7 Niche Analyst", version="0.2.0")


@app.post("/analyze", response_model=AnalyzeResponse)
def analyze_niches(request: AnalyzeRequest) -> AnalyzeResponse:
    """Cluster retrieved evidence into named niches with rising/flat/saturated labels."""
    try:
        return analyze(request)
    except ValueError as error:
        raise HTTPException(422, str(error)) from error


@app.post("/niches", response_model=AnalyzeResponse)
def list_niches(request: AnalyzeRequest) -> AnalyzeResponse:
    """Alias of /analyze kept for the documented M7 route name."""
    return analyze_niches(request)


@app.get("/")
async def root():
    return {"module": "M7", "description": "Niche & Trend Analyst"}
