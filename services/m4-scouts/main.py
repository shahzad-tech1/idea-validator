"""M4 — Scouts (scheduled & on-demand data collection via M5)."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from shared.app_factory import create_app

app = create_app("M4 Scouts", version="0.1.0")


@app.get("/")
async def root():
    return {"module": "M4", "description": "Scouts"}
