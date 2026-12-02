"""M5 — Tool Layer (sole internet exit, allow-list, rate-limit, sanitizer)."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from fastapi import HTTPException
from shared.app_factory import create_app
from shared.schemas import FetchRequest, FetchResponse
from datetime import datetime

app = create_app("M5 Tool Layer", version="0.1.0")

ALLOWED_DOMAINS: set[str] = set()  # populated from config at startup


@app.post("/fetch", response_model=FetchResponse)
async def fetch(request: FetchRequest):
    """Sole external internet exit. Domain allow-list enforced here."""
    from urllib.parse import urlparse
    domain = urlparse(request.url).netloc
    if ALLOWED_DOMAINS and domain not in ALLOWED_DOMAINS:
        raise HTTPException(status_code=403, detail=f"Domain not in allow-list: {domain}")
    # TODO: implement robots.txt check, rate limiting, caching, injection sanitizer
    raise HTTPException(status_code=501, detail="Not yet implemented")


@app.get("/")
async def root():
    return {"module": "M5", "description": "Tool Layer — sole internet exit"}
