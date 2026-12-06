"""M13 AgenticOps: traces, budgets, prompt registry, drift, and dashboard."""

from __future__ import annotations

import os
import sys
from datetime import UTC, datetime
from typing import Any

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from fastapi import FastAPI
from pydantic import BaseModel, Field
from shared.app_factory import create_app
from shared.schemas import TraceRecord

try:
    from agentic.ops import (
        PromptVersion,
        SQLiteTraceStore,
        check_budget,
        drift_report,
        measured_latencies,
        usage_reported,
    )
except ModuleNotFoundError:
    from services.agentic.ops import (
        PromptVersion,
        SQLiteTraceStore,
        check_budget,
        drift_report,
        measured_latencies,
        usage_reported,
    )


class BudgetRequest(BaseModel):
    spend_usd: float = Field(ge=0)
    estimated_cost_usd: float = Field(ge=0)
    budget_usd: float = Field(ge=0)
    approved: bool = False


class PromptRequest(BaseModel):
    key: str = Field(min_length=1, max_length=100)
    version: str = Field(min_length=1, max_length=50)
    template: str = Field(min_length=1, max_length=20_000)
    rubric_version: str = Field(min_length=1, max_length=100)


class DriftRequest(BaseModel):
    baseline: list[dict[str, float]] = Field(default_factory=list)
    current: list[dict[str, float]] = Field(default_factory=list)


app: FastAPI = create_app("M13 AgenticOps", version="0.2.0")
store = SQLiteTraceStore(os.getenv("M13_TRACE_DB_PATH", "/tmp/m13-agenticops.sqlite3"))
prompts: dict[tuple[str, str], PromptVersion] = {}
latest_drift: dict[str, Any] = {}


@app.post("/trace")
async def record_trace(event: TraceRecord) -> dict[str, Any]:
    store.record(event)
    return {"recorded": True, "run_id": event.run_id, "summary": store.summary(event.run_id)}


@app.get("/runs/{run_id}/trace")
async def get_trace(run_id: str) -> dict[str, Any]:
    events = store.get(run_id)
    return {
        "run_id": run_id,
        "events": [event.model_dump(mode="json") for event in events],
        "summary": store.summary(run_id),
    }


@app.get("/runs/{run_id}/summary")
async def get_summary(run_id: str) -> dict[str, Any]:
    return {"run_id": run_id, "summary": store.summary(run_id)}


@app.post("/budget/check")
async def budget_check(request: BudgetRequest) -> dict[str, Any]:
    return check_budget(**request.model_dump()).__dict__


@app.post("/registry/prompts")
async def register_prompt(request: PromptRequest) -> dict[str, Any]:
    item = PromptVersion(**request.model_dump())
    prompts[(item.key, item.version)] = item
    return request.model_dump()


@app.get("/registry/prompts")
async def list_prompts() -> dict[str, Any]:
    items = sorted(prompts.values(), key=lambda item: (item.key, item.version))
    return {"prompts": [item.__dict__ for item in items]}


@app.post("/drift")
async def calculate_drift(request: DriftRequest) -> dict[str, Any]:
    global latest_drift
    latest_drift = drift_report(request.baseline, request.current)
    return latest_drift


@app.get("/dashboard")
async def dashboard() -> dict[str, Any]:
    events = store.all_events()
    runs = {event.run_id for event in events}
    measured_usage = [event for event in events if event.cost_usd is not None and usage_reported(event)]
    cost = sum(event.cost_usd for event in measured_usage)
    latency = measured_latencies(events)
    return {
        "schema_version": "agenticops.dashboard.v1",
        "generated_at": datetime.now(UTC).isoformat(),
        "runs": {"total": len(runs), "events": len(events)},
        "spend_usd": {"total": round(cost, 6) if measured_usage else None, "average_per_run": round(cost / len({event.run_id for event in measured_usage}), 6) if measured_usage else None, "events": len(measured_usage)},
        "latency_ms": {"average": round(sum(latency) / len(latency), 2) if latency else None, "max": max(latency) if latency else None, "samples": len(latency)},
        "errors": {"events": sum(event.error is not None for event in events)},
        "cache_hit_rate": round(sum(event.cache_hit for event in events) / len(events), 4) if events else 0.0,
        "evaluation": {"cases": 0, "passed": 0, "pass_rate": 0.0},
        "drift": latest_drift,
        "recent_runs": sorted(runs)[-10:],
    }


@app.get("/")
async def root() -> dict[str, str]:
    return {"module": "M13", "description": "AgenticOps"}
