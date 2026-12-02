"""M8 three-role idea debate with evidence-backed acceptance."""

from __future__ import annotations

from dataclasses import dataclass
from collections.abc import Callable


@dataclass(frozen=True)
class CandidateIdea:
    title: str
    summary: str
    evidence_ids: tuple[str, ...]


@dataclass(frozen=True)
class DebateResult:
    accepted: tuple[CandidateIdea, ...]
    dropped: tuple[CandidateIdea, ...]
    rounds: int


def debate(
    ideas: list[CandidateIdea],
    skeptic: Callable[[CandidateIdea], bool],
    *,
    max_rounds: int = 3,
) -> DebateResult:
    """Drop ideas defeated by Skeptic; never return an evidence-free idea."""

    active = [idea for idea in ideas if idea.evidence_ids]
    dropped = [idea for idea in ideas if not idea.evidence_ids]
    for round_number in range(1, max_rounds + 1):
        rejected = [idea for idea in active if not skeptic(idea)]
        if not rejected:
            return DebateResult(tuple(active), tuple(dropped), round_number)
        dropped.extend(rejected)
        active = [idea for idea in active if idea not in rejected]
        if not active:
            break
    return DebateResult(tuple(active), tuple(dropped), max_rounds)
