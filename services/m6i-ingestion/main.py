"""M6i — Ingestion pipeline (deduplicate, embed, index)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from shared.app_factory import create_app

app = create_app("M6i Ingestion", version="0.1.0")


@app.post("/ingest")
async def ingest():
    """Trigger idempotent ingestion run."""
    # TODO: implement ingestion pipeline
    return {"status": "not_implemented"}


@app.get("/")
async def root():
    return {"module": "M6i", "description": "Ingestion Pipeline"}
