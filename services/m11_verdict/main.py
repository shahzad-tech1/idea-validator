"""M11 — Deterministic Verdict Engine (zero LLM calls)."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from shared.app_factory import create_app
from shared.schemas import VerdictInput, VerdictOutput
try:
    from .engine import compute_verdict
except ImportError:  # Supports uvicorn main:app from the service directory.
    from engine import compute_verdict

app = create_app("M11 Verdict Engine", version="0.1.0")


@app.post("/verdict", response_model=VerdictOutput)
async def verdict(payload: VerdictInput):
    """Compute deterministic GO/PIVOT/NO-GO verdict."""
    return compute_verdict(payload)


@app.post("/whatif", response_model=VerdictOutput)
async def whatif(payload: VerdictInput):
    """Return what-if suggestions for flipping verdict to GO."""
    return compute_verdict(payload, what_if=True)


@app.get("/")
async def root():
    return {"module": "M11", "description": "Deterministic Verdict Engine"}
