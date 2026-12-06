"""M3 — Orchestrator (Discover & Validate state machines)."""
import asyncio
import json
import logging
import os
import time
from typing import Literal

import httpx
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from services.agentic.execution import execute_workflow
from services.shared.app_factory import create_app
from services.shared.schemas import TraceRecord, WorkflowRequest

app = create_app("M3 Orchestrator", version="0.1.0")
logger = logging.getLogger(__name__)
TRACE_TIMEOUT_SECONDS = 0.5


async def forward_trace(
    client: httpx.AsyncClient, event: dict, *, latency_ms: int | None = None,
    elapsed_step: int | None = None, error_kind: str | None = None,
) -> None:
    """Record observed workflow state, never request text or result contents."""
    try:
        trace = TraceRecord(
            run_id=event["run_id"],
            step_id=event["step_id"],
            agent=event["agent"],
            kind="decision",
            output={
                "event": event["event"],
                "status": event["status"],
                # Workflow state events do not report provider usage.
                "usage_basis": "not_reported",
                "latency_for_step": elapsed_step,
                "error_kind": error_kind,
            },
            latency_ms=latency_ms,
            error=("Workflow dependency error" if error_kind else None),
        )
        url = os.getenv("M13_URL", "http://m13-agenticops:8013").rstrip("/") + "/trace"
        async with asyncio.timeout(TRACE_TIMEOUT_SECONDS):
            response = await client.post(
                url, json=trace.model_dump(mode="json"), timeout=TRACE_TIMEOUT_SECONDS,
            )
            response.raise_for_status()
    except Exception as exc:
        # HTTP exception strings may include credentials, URLs or response text.
        logger.warning("M13 trace delivery failed (%s)", type(exc).__name__)


class ExecutionRequest(BaseModel):
    run_id: str
    kind: Literal["discover", "validate"]
    request: WorkflowRequest
    step_offset: int = Field(default=0, ge=0)


@app.post("/execute")
async def execute(payload: ExecutionRequest):
    async def stream():
        last_step = payload.step_offset
        stage_started = None
        async with httpx.AsyncClient() as client:
            try:
                async with asyncio.timeout(150):
                    async for event in execute_workflow(payload.run_id, payload.kind, payload.request, client,
                                                            step_offset=payload.step_offset):
                        elapsed = round((time.monotonic() - stage_started) * 1000) if stage_started is not None else None
                        previous_step = last_step if stage_started is not None else None
                        last_step = event["step_id"]
                        await forward_trace(client, event, latency_ms=elapsed, elapsed_step=previous_step,
                                            error_kind="scoring_fallback" if event["event"] == "scoring_fallback" else None)
                        yield json.dumps(event) + "\n"
                        stage_started = time.monotonic()
            except Exception as exc:
                logger.error("Workflow failed (%s)", type(exc).__name__)
                event = {"event": "failed", "run_id": payload.run_id, "step_id": last_step + 1,
                         "agent": "M3", "status": "failed", "cost_usd": 0.0,
                         "message": "Workflow dependency failed or timed out. Check service logs."}
                elapsed = round((time.monotonic() - stage_started) * 1000) if stage_started is not None else None
                await forward_trace(client, event, latency_ms=elapsed,
                                    elapsed_step=last_step if stage_started is not None else None,
                                    error_kind=type(exc).__name__)
                yield json.dumps(event) + "\n"
    return StreamingResponse(stream(), media_type="application/x-ndjson")


@app.get("/")
async def root():
    return {"module": "M3", "description": "Orchestrator"}
