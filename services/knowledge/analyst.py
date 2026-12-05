"""M7 deterministic niche, trend, and gap features."""

from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass

from .cards import Card


@dataclass(frozen=True)
class NicheAnalysis:
    name: str
    card_ids: tuple[str, ...]
    monthly_counts: dict[str, int]
    trend: str
    gap_score: float


def _niche(card: Card) -> str:
    text = f"{card.title} {card.text}".lower()
    if "workflow" in text or "automation" in text:
        return "workflow automation"
    if "health" in text:
        return "health technology"
    return "general software"


def analyze(cards: list[Card]) -> tuple[NicheAnalysis, ...]:
    grouped: dict[str, list[Card]] = defaultdict(list)
    for card in cards:
        grouped[_niche(card)].append(card)
    results: list[NicheAnalysis] = []
    for name, group in sorted(grouped.items()):
        counts = Counter(
            card.published_at.strftime("%Y-%m") for card in group if card.published_at
        )
        values = list(counts.values())
        first, last = (values[0], values[-1]) if values else (0, 0)
        trend = (
            "rising" if last > first else "saturated" if len(group) > 100 else "flat"
        )
        results.append(
            NicheAnalysis(
                name,
                tuple(sorted(card.card_id for card in group)),
                dict(sorted(counts.items())),
                trend,
                round(len(group) / max(1, len({card.source for card in group})), 3),
            )
        )
    return tuple(results)
