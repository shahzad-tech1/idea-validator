"""M6i — Ingestion pipeline (deduplicate, embed, index)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

import httpx
from fastapi import HTTPException
from pydantic import BaseModel, Field
from shared.app_factory import create_app

from services.knowledge.collection import collect, store_cards

app = create_app("M6i Ingestion", version="0.1.0")


class IngestRequest(BaseModel):
    query: str = Field(min_length=3, max_length=2000)


@app.post("/ingest")
def ingest(payload: IngestRequest):
    """Collect real public records through M5 and atomically index them."""
    try:
        with httpx.Client(timeout=25) as client:
            cards, queries = collect(payload.query, client, os.getenv("M5_URL", "http://m5-tool-layer:8004"))
        inserted = store_cards(os.getenv("KB_DYNAMIC_DB", "/tmp/knowledge/cards.sqlite3"), cards)
        return {"status": "completed", "queries": queries, "fetched": len(cards), "inserted": inserted}
    except (httpx.HTTPError, ValueError, KeyError) as error:
        raise HTTPException(503, "Evidence provider unavailable or invalid") from error


@app.get("/")
async def root():
    return {"module": "M6i", "description": "Ingestion Pipeline"}
