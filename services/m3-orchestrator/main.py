"""M3 — Orchestrator (Discover & Validate state machines)."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from shared.app_factory import create_app

app = create_app("M3 Orchestrator", version="0.1.0")


@app.get("/")
async def root():
    return {"module": "M3", "description": "Orchestrator"}
