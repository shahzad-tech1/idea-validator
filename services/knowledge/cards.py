"""M6i deterministic card identity, deduplication, and chunking."""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import UTC, date, datetime
from hashlib import sha256


@dataclass(frozen=True)
class RawRecord:
    source: str
    source_id: str
    url: str
    title: str
    text: str
    published_at: date | None = None


@dataclass(frozen=True)
class Card:
    card_id: str
    source: str
    source_id: str
    url: str
    title: str
    text: str
    published_at: date | None
    retrieved_at: datetime
    niche: str | None = None
    chunks: tuple[str, ...] = ()


def normalize(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower())


def card_id(record: RawRecord) -> str:
    identity = f"{record.source}|{record.source_id}|{record.url}"
    return sha256(identity.encode()).hexdigest()[:24]


def chunk_text(text: str, size: int = 400) -> tuple[str, ...]:
    words = normalize(text).split()
    return tuple(
        " ".join(words[index : index + size]) for index in range(0, len(words), size)
    ) or ("",)


def to_card(record: RawRecord, retrieved_at: datetime | None = None) -> Card:
    retrieved_at = retrieved_at or datetime.now(UTC)
    return Card(
        card_id(record),
        record.source,
        record.source_id,
        record.url,
        record.title.strip(),
        record.text.strip(),
        record.published_at,
        retrieved_at,
        chunks=chunk_text(record.text),
    )


@dataclass
class CardStore:
    cards: dict[str, Card] = field(default_factory=dict)

    def upsert(self, record: RawRecord) -> bool:
        card = to_card(record)
        if card.card_id in self.cards:
            return False
        self.cards[card.card_id] = card
        return True

    def ingest(self, records: list[RawRecord]) -> int:
        return sum(self.upsert(record) for record in records)
