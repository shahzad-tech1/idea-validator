"""M4 — Scouts: on-demand collection requests.

Fetching happens only in M5 (/fetch); M6i performs the bounded collection and
idempotent indexing into the store M6 reads. M3 calls /scout only after the
M12 budget gate allows it.
"""

import os

import httpx
from fastapi import HTTPException

from services.agentic.contracts import ScoutRequest, ScoutResponse
from services.knowledge.collection import focused_query
from services.shared.app_factory import create_app

app = create_app("M4 Scouts", version="0.2.0")


@app.post("/scout", response_model=ScoutResponse)
def scout(request: ScoutRequest) -> ScoutResponse:
    try:
        focused_query(request.query)
    except ValueError as error:
        raise HTTPException(422, str(error)) from error
    url = os.getenv("M6I_URL", "http://m6i-ingestion:8006").rstrip("/") + "/ingest"
    try:
        response = httpx.post(url, json={"query": request.query}, timeout=40)
        response.raise_for_status()
        body = response.json()
        return ScoutResponse(status="completed", pages_requested=request.max_pages,
                             fetched=int(body.get("fetched", 0)), inserted=int(body.get("inserted", 0)),
                             queries=[str(q) for q in body.get("queries", [])][:5])
    except (httpx.HTTPError, ValueError, TypeError):
        return ScoutResponse(status="unavailable", pages_requested=request.max_pages, fetched=0, inserted=0)


@app.get("/")
async def root():
    return {"module": "M4", "description": "Scouts"}
