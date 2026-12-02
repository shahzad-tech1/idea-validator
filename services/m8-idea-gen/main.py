"""M8 — Idea Generator (Ideator / Gap Analyst / Skeptic debate)."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from shared.app_factory import create_app

app = create_app("M8 Idea Generator", version="0.1.0")


@app.get("/")
async def root():
    return {"module": "M8", "description": "Idea Generator — debate agents"}
