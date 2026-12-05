"""Deterministic replay comparison for recorded agent behavior."""

from __future__ import annotations

import json
from collections.abc import Callable
from dataclasses import dataclass
from pathlib import Path
from typing import Any


@dataclass(frozen=True)
class ReplayCase:
    case_id: str
    input_data: dict[str, Any]
    expected_events: tuple[dict[str, Any], ...]


@dataclass(frozen=True)
class ReplayResult:
    case_id: str
    passed: bool
    actual_events: tuple[dict[str, Any], ...]
    mismatch_index: int | None = None


def load_replay_cases(path: Path) -> list[ReplayCase]:
    """Load versioned JSON replay fixtures without executing arbitrary code."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        raise TypeError("replay fixture must contain a list")
    return [
        ReplayCase(
            case_id=item["case_id"],
            input_data=item["input"],
            expected_events=tuple(item["expected_events"]),
        )
        for item in payload
    ]


def replay_case(
    case: ReplayCase,
    runner: Callable[[dict[str, Any]], list[dict[str, Any]]],
) -> ReplayResult:
    actual = tuple(runner(case.input_data))
    expected = case.expected_events
    mismatch_index = next(
        (index for index, pair in enumerate(zip(expected, actual)) if pair[0] != pair[1]),
        None,
    )
    if mismatch_index is None and len(expected) != len(actual):
        mismatch_index = min(len(expected), len(actual))
    return ReplayResult(
        case_id=case.case_id,
        passed=mismatch_index is None,
        actual_events=actual,
        mismatch_index=mismatch_index,
    )


def evaluate_replays(
    cases: list[ReplayCase],
    runner: Callable[[dict[str, Any]], list[dict[str, Any]]],
) -> list[ReplayResult]:
    return [replay_case(case, runner) for case in cases]
