"""M9 scorer lanes with explicit dimension ownership and abstention."""

from __future__ import annotations

from collections.abc import Callable
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass

from services.shared.schemas import DimensionScore

LANE_DIMENSIONS: dict[str, tuple[str, ...]] = {
    "demand_pain": ("demand_pain",),
    "competition_differentiation": ("competition", "differentiation"),
    "feasibility": ("feasibility", "learning"),
    "risk": ("risk",),
}


@dataclass(frozen=True)
class LaneResult:
    lane: str
    scores: tuple[DimensionScore, ...]
    abstained: bool = False
    reason: str | None = None


Scorer = Callable[[str, list[str], str], list[DimensionScore]]


def score_lanes(
    idea: str,
    evidence_ids: list[str],
    rubric_version: str,
    scorer: Scorer,
) -> tuple[LaneResult, ...]:
    """Execute four lanes concurrently and preserve deterministic lane order."""

    if not evidence_ids:
        return tuple(LaneResult(lane, (), True, "no evidence IDs retrieved") for lane in LANE_DIMENSIONS)

    def run(lane: str) -> LaneResult:
        scores = tuple(scorer(lane, evidence_ids, rubric_version))
        expected = set(LANE_DIMENSIONS[lane])
        actual = {score.dimension for score in scores}
        if actual != expected:
            raise ValueError(f"{lane} returned dimensions {sorted(actual)}, expected {sorted(expected)}")
        return LaneResult(lane, scores)

    with ThreadPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(run, LANE_DIMENSIONS))
    flattened = [score for result in results for score in result.scores]
    if len({score.dimension for score in flattened}) != 6:
        raise ValueError("scorer aggregate must contain each of six dimensions exactly once")
    return tuple(results)
