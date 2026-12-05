"""In-process AgenticOps primitives used by M13 and deterministic tests."""

from __future__ import annotations

import json
import sqlite3
from collections import defaultdict
from dataclasses import dataclass
from statistics import mean
from threading import RLock
from typing import Any

from services.shared.schemas import AgentTraceEvent


@dataclass(frozen=True)
class BudgetDecision:
    allowed: bool
    paused: bool
    spend_usd: float
    estimated_cost_usd: float
    budget_usd: float
    reason: str | None = None


def check_budget(
    spend_usd: float,
    estimated_cost_usd: float,
    budget_usd: float,
    approved: bool = False,
) -> BudgetDecision:
    projected = spend_usd + estimated_cost_usd
    if projected <= budget_usd or approved:
        return BudgetDecision(True, False, spend_usd, estimated_cost_usd, budget_usd)
    return BudgetDecision(
        False,
        True,
        spend_usd,
        estimated_cost_usd,
        budget_usd,
        reason="budget approval required",
    )


class TraceStore:
    """Thread-safe trace store with run summaries for dashboard consumers."""

    def __init__(self) -> None:
        self._events: dict[str, list[AgentTraceEvent]] = defaultdict(list)
        self._lock = RLock()

    def record(self, event: AgentTraceEvent) -> AgentTraceEvent:
        with self._lock:
            self._events[event.run_id].append(event)
        return event

    def get(self, run_id: str) -> list[AgentTraceEvent]:
        with self._lock:
            return list(self._events.get(run_id, ()))

    def summary(self, run_id: str) -> dict[str, Any]:
        events = self.get(run_id)
        return summarize_events(events)

    def all_events(self) -> list[AgentTraceEvent]:
        with self._lock:
            return [event for events in self._events.values() for event in events]


class SQLiteTraceStore:
    """Durable local trace store; production deployments can point it at a PVC."""

    def __init__(self, path: str) -> None:
        self.path = path
        self._uri = path == ":memory:"
        self._db_path = "file:m13-agenticops?mode=memory&cache=shared" if self._uri else path
        self._lock = RLock()
        self._keeper = self._connect() if self._uri else None
        with self._connect() as connection:
            connection.execute(
                "CREATE TABLE IF NOT EXISTS trace_events "
                "(run_id TEXT NOT NULL, step_id INTEGER NOT NULL, ts TEXT NOT NULL, "
                "event_json TEXT NOT NULL, PRIMARY KEY (run_id, step_id, ts))"
            )

    def _connect(self) -> sqlite3.Connection:
        return sqlite3.connect(self._db_path, uri=self._uri)

    def record(self, event: AgentTraceEvent) -> AgentTraceEvent:
        payload = json.dumps(event.model_dump(mode="json"), sort_keys=True)
        with self._lock, self._connect() as connection:
            connection.execute(
                "INSERT OR REPLACE INTO trace_events (run_id, step_id, ts, event_json) VALUES (?, ?, ?, ?)",
                (event.run_id, event.step_id, event.ts.isoformat(), payload),
            )
        return event

    def get(self, run_id: str) -> list[AgentTraceEvent]:
        with self._lock, self._connect() as connection:
            rows = connection.execute(
                "SELECT event_json FROM trace_events WHERE run_id = ? ORDER BY step_id, ts", (run_id,)
            ).fetchall()
        return [AgentTraceEvent.model_validate(json.loads(row[0])) for row in rows]

    def summary(self, run_id: str) -> dict[str, Any]:
        return summarize_events(self.get(run_id))

    def all_events(self) -> list[AgentTraceEvent]:
        with self._lock, self._connect() as connection:
            rows = connection.execute("SELECT event_json FROM trace_events ORDER BY run_id, step_id, ts").fetchall()
        return [AgentTraceEvent.model_validate(json.loads(row[0])) for row in rows]


def summarize_events(events: list[AgentTraceEvent]) -> dict[str, Any]:
    return {
        "events": len(events),
        "steps": len({event.step_id for event in events}),
        "tokens_in": sum(event.tokens_in for event in events),
        "tokens_out": sum(event.tokens_out for event in events),
        "cost_usd": round(sum(event.cost_usd for event in events), 6),
        "latency_ms": round(mean(event.latency_ms for event in events), 2) if events else 0.0,
        "cache_hits": sum(event.cache_hit for event in events),
        "retries": sum(event.retries for event in events),
        "rubric_versions": sorted({event.rubric_version for event in events}),
        "errors": sum(event.error is not None for event in events),
    }


@dataclass(frozen=True)
class PromptVersion:
    key: str
    version: str
    template: str
    rubric_version: str


class PromptRegistry:
    def __init__(self) -> None:
        self._items: dict[tuple[str, str], PromptVersion] = {}
        self._lock = RLock()

    def register(self, item: PromptVersion) -> PromptVersion:
        with self._lock:
            self._items[(item.key, item.version)] = item
        return item

    def get(self, key: str, version: str) -> PromptVersion | None:
        with self._lock:
            return self._items.get((key, version))

    def list(self) -> list[PromptVersion]:
        with self._lock:
            return sorted(self._items.values(), key=lambda item: (item.key, item.version))


def drift_report(
    baseline: list[dict[str, float]], current: list[dict[str, float]]
) -> dict[str, Any]:
    """Compare metric means and return deterministic absolute/relative deltas."""
    metrics = sorted({key for row in baseline + current for key in row})
    result: dict[str, Any] = {"baseline_samples": len(baseline), "current_samples": len(current), "metrics": {}}
    for metric in metrics:
        old = mean(row[metric] for row in baseline if metric in row) if any(metric in row for row in baseline) else 0.0
        new = mean(row[metric] for row in current if metric in row) if any(metric in row for row in current) else 0.0
        result["metrics"][metric] = {
            "baseline_mean": round(old, 6),
            "current_mean": round(new, 6),
            "absolute_delta": round(new - old, 6),
            "relative_delta": round((new - old) / old, 6) if old else None,
        }
    return result
