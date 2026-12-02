"""M1 — API Gateway & Web UI backend."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from shared.app_factory import create_app

app = create_app("M1 API Gateway", version="0.1.0")


@app.get("/")
async def root():
    return {"module": "M1", "description": "API Gateway"}
