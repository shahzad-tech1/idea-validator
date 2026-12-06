"""Mechanical checks for the proposed evidence-coverage scoring policy."""

import math

from services.shared.schemas import DimensionScore


def validate_proposed_score(score: DimensionScore) -> None:
    statuses = [score.features.get(f"check_{index}") for index in range(1, 6)]
    if any(value not in ("supported", "contradicted", "unknown") for value in statuses):
        raise ValueError("each dimension must report five valid check statuses")
    assessed = sum(value != "unknown" for value in statuses)
    supported = statuses.count("supported")
    if score.confidence == 0:
        if score.score != 0 or score.evidence_ids:
            raise ValueError("abstention must use zero score and no citations")
        return
    if assessed < 3:
        raise ValueError("at least three assessed checks are required for a score")
    expected = min(assessed, math.floor(5 * supported / assessed + 0.5))
    if score.score != expected:
        raise ValueError("score does not match the assessed-check calculation and cap")
    ceiling = 0.6 if assessed == 5 else 0.4
    if score.confidence not in (0.2, 0.4, 0.6) or score.confidence > ceiling:
        raise ValueError("confidence is outside the proposed heuristic levels")
