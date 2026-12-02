"""Production challenge adjustment pipeline for M11."""

from __future__ import annotations

from copy import deepcopy
from collections.abc import Iterable

from .config import VerdictConfig, get_config
from services.shared.schemas import DimensionScore


def apply_challenge(
    scores: list[DimensionScore],
    objections: Iterable[dict[str, object]],
    cfg: VerdictConfig | None = None,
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
            score.score = max(0.0, score.score - min(config.challenge_max_penalty, config.challenge_score_penalty * count))
            score.confidence = max(0.0, score.confidence - config.challenge_confidence_penalty * count)
    return adjusted
