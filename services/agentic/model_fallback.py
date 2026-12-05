"""M10 local-model boundary with injectable hosted fallback."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from services.shared.schemas import DimensionScore


@dataclass(frozen=True)
class ModelResult:
    scores: tuple[DimensionScore, ...]
    provider: str
    fallback_used: bool


def infer_with_fallback(
    local: Callable[[], list[DimensionScore]],
    hosted: Callable[[], list[DimensionScore]],
    *,
    local_retries: int = 1,
) -> ModelResult:
    """Use local inference first; fallback only after bounded local failure."""

    for _ in range(local_retries + 1):
        try:
            scores = tuple(local())
            if not scores:
                raise ValueError("local model returned no scores")
            return ModelResult(scores, "local", False)
        except (RuntimeError, ValueError, TimeoutError):
            continue
    scores = tuple(hosted())
    if not scores:
        raise ValueError("hosted model returned no scores")
    return ModelResult(scores, "hosted", True)
