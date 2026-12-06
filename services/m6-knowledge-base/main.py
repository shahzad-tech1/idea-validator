"""M6: lexical retrieval from configured source cards."""

import logging
import os

import httpx
from fastapi import HTTPException

from services.shared.app_factory import create_app
from services.shared.schemas import SearchRequest, SearchResponse
from services.workflow_providers import search_cards

app = create_app("M6 Knowledge Base", version="0.1.0")


@app.post("/search", response_model=SearchResponse)
def search(request: SearchRequest) -> SearchResponse:
    """Lexical retrieval from configured source cards, capped at 20 results."""
    try:
        result = search_cards(request)
        # Collection is explicitly enabled by deployment configuration. Public
        # network access stays in M5; provider outages preserve existing results.
        ingestion = os.getenv("M6_INGESTION_URL", "").strip()
        if ingestion and request.allow_collection and result.total_found < 3:
            try:
                response = httpx.post(ingestion.rstrip("/") + "/ingest",
                                      json={"query": request.query}, timeout=35)
                response.raise_for_status()
                result = search_cards(request)
            except httpx.HTTPError:
                logging.getLogger(__name__).warning("Dynamic evidence collection unavailable")
        return result
    except OSError as error:
        raise HTTPException(503, "KB source data unavailable or invalid") from error
    except ValueError as error:
        raise HTTPException(422, str(error)) from error


@app.get("/")
async def root():
    return {"module": "M6", "description": "Knowledge Base / RAG"}
