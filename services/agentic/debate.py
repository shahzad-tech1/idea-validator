"""Source-excerpt review stages and a legacy Boolean callback helper."""

from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass
import re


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
    """Legacy callback filter; a Boolean alone does not establish evidence support."""

    if not 1 <= max_rounds <= 3:
        raise ValueError("max_rounds must be between 1 and 3")
    active = [idea for idea in ideas if idea.evidence_ids]
    dropped = [idea for idea in ideas if not idea.evidence_ids]
    if not active:
        return DebateResult((), tuple(dropped), 0)
    for round_number in range(1, max_rounds + 1):
        rejected = [idea for idea in active if not skeptic(idea)]
        if not rejected:
            return DebateResult(tuple(active), tuple(dropped), round_number)
        dropped.extend(rejected)
        active = [idea for idea in active if idea not in rejected]
        if not active:
            return DebateResult((), tuple(dropped), round_number)
    return DebateResult(tuple(active), tuple(dropped), max_rounds)


# These cues identify passages for review; they do not prove a gap or defeat.
GAP_CUES = re.compile(r"\b(missing|lack|unsupported|difficult|problem|complaint)\w*\b", re.I)
SKEPTIC_CUES = re.compile(r"\b(risk|privacy|security|expensive|limitation|competitor|alternative)\w*\b", re.I)


def gap_analyst(evidence):
    """Identify potentially relevant gap passages for human review."""
    return [(item.evidence_id, item.quote) for item in evidence if GAP_CUES.search(item.quote)]


def skeptic(evidence):
    """Identify potentially relevant counterevidence without judging entailment."""
    return [(item.evidence_id, item.quote) for item in evidence if SKEPTIC_CUES.search(item.quote)]


def critic(excerpts, evidence):
    """M8 helper: filter unknown IDs and text absent from retrieved excerpts."""
    sources = {item.evidence_id: item.quote for item in evidence}
    return [(source_id, quote) for source_id, quote in excerpts
            if source_id in sources and quote.strip() and quote in sources[source_id]]
