"""Production challenge adjustment pipeline for M11."""

from __future__ import annotations

from collections.abc import Iterable
from copy import deepcopy

from services.shared.schemas import DimensionScore

from .config import VerdictConfig, get_config


def apply_challenge(
    scores: list[DimensionScore],
    objections: Iterable[dict[str, object]],
    cfg: VerdictConfig | None = None,
    previous_counts: dict[str, int] | None = None,
) -> list[DimensionScore]:
    """Apply only accepted, evidence-backed objections, capped per dimension."""

    config = cfg or get_config()
    adjusted = deepcopy(scores)
    penalties: dict[str, int] = {}
    for objection in objections:
        if objection.get("accepted") is not True or not objection.get("evidence_ids"):
            continue
        dimension = objection.get("dimension")
        if not isinstance(dimension, str):
            continue
        penalties[dimension] = penalties.get(dimension, 0) + 1
    for score in adjusted:
        count = penalties.get(score.dimension, 0)
        if count:
            used = (previous_counts or {}).get(score.dimension, 0) * config.challenge_score_penalty
            remaining = max(0.0, config.challenge_max_penalty - used)
            score.score = max(0.0, score.score - min(remaining, config.challenge_score_penalty * count))
            score.confidence = max(0.0, score.confidence - config.challenge_confidence_penalty * count)
    return adjusted
