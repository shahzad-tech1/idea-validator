"""M10 — Fine-tuned scoring model inference service."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from fastapi import HTTPException
from shared.app_factory import create_app
from shared.schemas import DimensionScore
from typing import Any

app = create_app("M10 Scorer", version="0.1.0")


@app.post("/score", response_model=list[DimensionScore])
async def score(payload: dict[str, Any]):
    """Run fine-tuned LoRA model; falls back to hosted API if unavailable."""
    # TODO: implement local model + hosted fallback
    raise HTTPException(status_code=501, detail="Not yet implemented")


@app.get("/")
async def root():
    return {"module": "M10", "description": "Fine-tuned Scorer"}
