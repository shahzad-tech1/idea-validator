"""M7 — Niche & Trend Analyst."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from shared.app_factory import create_app

app = create_app("M7 Niche Analyst", version="0.1.0")


@app.get("/niches")
async def list_niches():
    """Return clustered niches with trend labels."""
    # TODO: implement clustering + trend computation
    return {"niches": []}


@app.get("/")
async def root():
    return {"module": "M7", "description": "Niche & Trend Analyst"}
