from datetime import date

import pytest

from services.knowledge.cards import CardStore, RawRecord, chunk_text
from services.knowledge.retrieval import HybridRetriever


def records(count: int = 1500) -> list[RawRecord]:
    sources = ("hackernews", "github", "yc")
    return [
        RawRecord(
            sources[index % 3],
            str(index),
            f"https://{sources[index % 3]}.test/{index}",
            f"Idea {index}",
            "workflow automation for student teams",
            date(2026, 1, 1),
        )
        for index in range(count)
    ]


def test_ingestion_is_idempotent_and_has_three_sources() -> None:
    store = CardStore()
    fixture = records()
    assert store.ingest(fixture) == 1500
    assert store.ingest(fixture) == 0
    assert len(store.cards) == 1500
    assert {card.source for card in store.cards.values()} == {
        "hackernews",
        "github",
        "yc",
    }


def test_chunking_is_deterministic_and_retrieval_cites_stable_card() -> None:
    assert chunk_text("one two three", size=2) == ("one two", "three")
    store = CardStore()
    store.ingest(
        [
            RawRecord(
                "github",
                "1",
                "https://github.test/1",
                "Automation",
                "workflow automation for teams",
            )
        ]
    )
    hits = HybridRetriever(store).search(
        "workflow automation", top_k=1, source="github"
    )
    assert len(hits) == 1
    assert hits[0].evidence.card_id == hits[0].card.card_id
    assert hits[0].evidence.url == hits[0].card.url


def test_retrieval_matches_punctuation_and_plural_variants() -> None:
    store = CardStore()
    store.ingest(
        [
            RawRecord(
                "github",
                "1",
                "https://github.test/1",
                "Student tools",
                "A tool for student teams.",
            )
        ]
    )
    assert len(HybridRetriever(store).search("students")) == 1
    assert len(HybridRetriever(store).search("teams")) == 1


def test_retrieval_limit_rejects_negative_and_accepts_zero() -> None:
    store = CardStore()
    store.ingest(records(3))
    retriever = HybridRetriever(store)
    assert retriever.search("workflow", top_k=0) == []
    assert len(retriever.search("workflow", top_k=1)) == 1
    with pytest.raises(ValueError, match="top_k must be non-negative"):
        retriever.search("workflow", top_k=-1)
