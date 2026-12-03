"""M3 — Orchestrator (Discover & Validate state machines)."""
import asyncio
import json
import logging
from typing import Literal

import httpx
from fastapi.responses import StreamingResponse
from pydantic import BaseModel

from services.agentic.execution import execute_workflow
from services.shared.app_factory import create_app
from services.shared.schemas import WorkflowRequest

app = create_app("M3 Orchestrator", version="0.1.0")


class ExecutionRequest(BaseModel):
    run_id: str
    kind: Literal["discover", "validate"]
    request: WorkflowRequest


@app.post("/execute")
async def execute(payload: ExecutionRequest):
    async def stream():
        try:
            async with httpx.AsyncClient() as client:
                async with asyncio.timeout(150):
                    async for event in execute_workflow(payload.run_id, payload.kind, payload.request, client):
                        yield json.dumps(event) + "\n"
        except Exception:
            logging.getLogger(__name__).exception("Workflow failed: %s", payload.run_id)
            yield json.dumps({"event": "failed", "run_id": payload.run_id, "step_id": 999,
                              "agent": "M3", "status": "failed", "cost_usd": 0.0,
                              "message": "Workflow dependency failed or timed out. Check service logs."}) + "\n"
    return StreamingResponse(stream(), media_type="application/x-ndjson")


@app.get("/")
async def root():
    return {"module": "M3", "description": "Orchestrator"}
