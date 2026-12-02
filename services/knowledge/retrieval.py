"""Deterministic hybrid lexical/vector-like retrieval with citations."""

from __future__ import annotations

import math
from dataclasses import dataclass
from datetime import date

from services.shared.schemas import EvidenceItem

from .cards import Card, CardStore, normalize


@dataclass(frozen=True)
class RetrievalHit:
    card: Card
    score: float
    evidence: EvidenceItem


def _tokens(value: str) -> set[str]:
    return set(normalize(value).split())


def _score(query: str, card: Card) -> float:
    query_tokens = _tokens(query); card_tokens = _tokens(f"{card.title} {card.text}")
    if not query_tokens: return 0.0
    lexical = len(query_tokens & card_tokens) / len(query_tokens)
    vector_like = len(query_tokens & card_tokens) / math.sqrt(max(1, len(query_tokens) * len(card_tokens)))
    return lexical * 0.7 + vector_like * 0.3


class HybridRetriever:
    def __init__(self, store: CardStore) -> None:
        self.store = store

    def search(self, query: str, *, top_k: int = 10, source: str | None = None, niche: str | None = None, published_after: date | None = None) -> list[RetrievalHit]:
        candidates = [card for card in self.store.cards.values() if (source is None or card.source == source) and (niche is None or card.niche == niche) and (published_after is None or (card.published_at and card.published_at >= published_after))]
        ranked = sorted(((card, _score(query, card)) for card in candidates), key=lambda item: (-item[1], item[0].card_id))
        return [RetrievalHit(card, score, EvidenceItem(evidence_id=f"evidence:{card.card_id}", card_id=card.card_id, quote=card.text[:280], source=card.source, url=card.url, retrieved_at=card.retrieved_at)) for card, score in ranked[:top_k] if score > 0]
