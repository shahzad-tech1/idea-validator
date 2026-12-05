"""M2 — Profile / Session / Cache backend."""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from shared.app_factory import create_app

app = create_app("M2 Backend", version="0.1.0")


@app.get("/")
async def root():
    return {"module": "M2", "description": "Profile / Session / Cache"}
