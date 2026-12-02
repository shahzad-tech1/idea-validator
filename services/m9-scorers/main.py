"""M9 — Validation Scorers (4 parallel scorers)."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from fastapi import HTTPException
from shared.app_factory import create_app
from shared.schemas import DimensionScore
from typing import Any

app = create_app("M9 Scorers", version="0.1.0")


@app.post("/score", response_model=list[DimensionScore])
async def score(payload: dict[str, Any]):
    """Score an idea across all dimensions. Abstains if evidence_ids empty."""
    # TODO: implement 4 parallel scorers with abstention guard
    raise HTTPException(status_code=501, detail="Not yet implemented")


@app.get("/")
async def root():
    return {"module": "M9", "description": "Validation Scorers"}
