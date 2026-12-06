"""Deterministic hybrid lexical/vector-like retrieval with citations."""

from __future__ import annotations

import math
import re
from dataclasses import dataclass
from datetime import date

from services.shared.schemas import EvidenceItem

from .cards import Card, CardStore


@dataclass(frozen=True)
class RetrievalHit:
    card: Card
    score: float
    evidence: EvidenceItem


def _tokens(value: str) -> set[str]:
    words = re.findall(r"[a-z0-9]+", value.lower())
    return {word[:-1] if len(word) > 4 and word.endswith("s")
            and not word.endswith(("ss", "us", "is")) else word for word in words}


def _score(query: str, card: Card) -> float:
    query_tokens = _tokens(query)
    card_tokens = _tokens(f"{card.title} {card.text}")
    if not query_tokens:
        return 0.0
    lexical = len(query_tokens & card_tokens) / len(query_tokens)
    vector_like = len(query_tokens & card_tokens) / math.sqrt(max(1, len(query_tokens) * len(card_tokens)))
    return lexical * 0.7 + vector_like * 0.3


class HybridRetriever:
    def __init__(self, store: CardStore) -> None:
        self.store = store

    def search(self, query: str, *, top_k: int = 10, source: str | None = None, niche: str | None = None, published_after: date | None = None) -> list[RetrievalHit]:
        if top_k < 0:
            raise ValueError("top_k must be non-negative")
        if top_k == 0:
            return []
        candidates = [card for card in self.store.cards.values() if (source is None or card.source == source) and (niche is None or card.niche == niche) and (published_after is None or (card.published_at and card.published_at >= published_after))]
        query_terms = _tokens(query)
        # A rare niche term carries more signal than a word repeated in most
        # candidates. Retain the existing lexical score as a tie breaker.
        indexed = [(card, _tokens(f"{card.title} {card.text}")) for card in candidates]
        frequencies = {term: 0 for term in query_terms}
        for _, card_terms in indexed:
            for term in query_terms & card_terms:
                frequencies[term] += 1
        weights = {term: math.log((len(candidates) + 1) / (count + 1)) + 1 for term, count in frequencies.items()}
        total_weight = max(sum(weights.values()), 1)
        def rank(card_terms: set[str]) -> float:
            overlap = query_terms & card_terms
            if not query_terms:
                return 0.0
            lexical = len(overlap) / len(query_terms)
            vector_like = len(overlap) / math.sqrt(max(1, len(query_terms) * len(card_terms)))
            return sum(weights[term] for term in overlap) / total_weight + 0.1 * (lexical * 0.7 + vector_like * 0.3)
        ranked = sorted(((card, rank(card_terms)) for card, card_terms in indexed), key=lambda item: (-item[1], item[0].card_id))
        return [RetrievalHit(card, score, EvidenceItem(evidence_id=f"evidence:{card.card_id}", card_id=card.card_id, quote=card.text[:280], source=card.source, url=card.url, retrieved_at=card.retrieved_at, published_at=card.published_at)) for card, score in ranked[:top_k] if score > 0]
