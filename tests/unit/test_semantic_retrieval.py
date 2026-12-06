"""Bounded retrieval checks plus an optional local real-model comparison."""

import os
from datetime import UTC, datetime
from hashlib import sha256

import numpy as np
import pytest

from services.knowledge import semantic
from services.knowledge.cards import Card
from services.knowledge.semantic import encoder, passages, search


class FakeEncoder:
    version = "fake-model-v1"

    def __init__(self):
        self.calls = []
        self.score = lambda text: 0.8

    def encode(self, text):
        self.calls.append(text)
        if text == self.query:
            return np.array([1.0, 0.0], dtype=np.float32)
        score = self.score(text)
        return np.array([score, (1 - score ** 2) ** 0.5], dtype=np.float32)


@pytest.fixture
def fake_encoder(tmp_path, monkeypatch):
    model = FakeEncoder()
    model.query = "python pandas dataframe merge"
    monkeypatch.setattr(semantic, "encoder", lambda path: model)
    monkeypatch.setenv("KB_EMBEDDING_PATH", "fake-model-path")
    monkeypatch.setenv("KB_VECTOR_DB", str(tmp_path / "vectors.sqlite3"))
    monkeypatch.setenv("KB_SEMANTIC_MIN", "0.5")
    return model


def make_card(card_id, text):
    return Card(str(card_id), "fixture", str(card_id), f"https://stackoverflow.com/questions/{card_id}",
                "", text, None, datetime.now(UTC))


def long_text(card_id, count=24):
    # Keep each sentence longer than a passage to avoid overlapping fixtures.
    return " ".join(f"Record {card_id} passage {index}: " + "neutral " * 45 + "."
                    for index in range(count))


def assert_exact_citation(hit):
    assert hit.evidence.quote in hit.card.text
    assert hit.evidence.url == hit.card.url
    assert hit.evidence.source == hit.card.source
    assert hit.evidence.card_id == hit.card.card_id
    assert hit.evidence.evidence_id == (
        hit.card.card_id + "#" + sha256(hit.evidence.quote.encode()).hexdigest()[:16])


def test_passages_are_bounded_deterministic_and_keep_lexical_tail():
    text = long_text(1, 200) + "\n<p>Python pandas dataframe merge handles nullable keys."
    terms = {"python", "pandas", "dataframe", "merge"}
    selected = passages(text, terms)
    assert len(selected) == semantic.MAX_PASSAGES_PER_CARD == 8
    assert selected == passages(text, terms)
    assert selected[0] == text[:280]
    assert selected[1] == "<p>Python pandas dataframe merge handles nullable keys."
    assert all(quote in text for quote in selected)
    assert all(len(quote) <= 280 for quote in selected)


def test_passage_ties_follow_source_order_and_ignore_blank_text():
    text = long_text(1)
    expected = [sentence[:280] for sentence in text.split(". ")][:8]
    assert passages(text, {"unmatched"}) == expected
    assert passages("   \n") == []
    assert passages("Exact short source.") == ["Exact short source."]


def test_cold_encode_budget_and_warm_cache_preserve_exact_quotes(fake_encoder):
    card = make_card(1, long_text(1, 200) + "\n<p>Python pandas dataframe merge uses nullable keys.")
    fake_encoder.score = lambda text: 0.95 if "nullable keys" in text else 0.2
    cold = search(fake_encoder.query, [card], 10)
    assert len(fake_encoder.calls) == 1 + semantic.MAX_PASSAGES_PER_CARD
    assert len(cold) == 1
    assert cold[0].evidence.quote == "<p>Python pandas dataframe merge uses nullable keys."
    assert_exact_citation(cold[0])
    fake_encoder.calls.clear()
    warm = search(fake_encoder.query, [card], 10)
    assert fake_encoder.calls == [fake_encoder.query]
    assert warm[0].evidence == cold[0].evidence


def test_card_and_passage_caps_bound_cold_encodes_for_large_input(fake_encoder):
    cards = [make_card(index, long_text(index, 10)) for index in range(1, 1501)]
    cards[-1] = make_card(1500, cards[-1].text + "\n<p>Python pandas dataframe merge handles joins.")
    hits = search(fake_encoder.query, cards, 1500)
    assert len(hits) == semantic.MAX_CANDIDATE_CARDS == 128
    assert len(fake_encoder.calls) == 1 + semantic.MAX_CANDIDATE_CARDS * semantic.MAX_PASSAGES_PER_CARD
    assert any(hit.card.card_id == "1500" for hit in hits)
    # Equal lexical scores retain input order within the fixed card budget.
    assert {hit.card.card_id for hit in hits} == {str(index) for index in range(1, 128)} | {"1500"}
    for hit in hits:
        assert_exact_citation(hit)


def test_first_passage_retains_strong_paraphrase_without_lexical_overlap(fake_encoder):
    fake_encoder.query = "collaborative university team matchmaking"
    first = "Learners locate compatible coursework partners. " + "context " * 45
    text = first + ". " + " ".join(
        fake_encoder.query + " unrelated background " * 20 + "." for _ in range(20))
    fake_encoder.score = lambda quote: 0.95 if quote.startswith("Learners locate") else 0.2
    hits = search(fake_encoder.query, [make_card(1, text)], 10)
    assert len(hits) == 1
    assert hits[0].evidence.quote == text[:280]
    assert len(fake_encoder.calls) <= 1 + semantic.MAX_PASSAGES_PER_CARD
    assert_exact_citation(hits[0])


def test_cached_vectors_are_scoped_to_model_version(fake_encoder):
    card = make_card(1, "Python pandas dataframe merge handles joins.")
    search(fake_encoder.query, [card], 1)
    fake_encoder.calls.clear()
    fake_encoder.version = "fake-model-v2"
    search(fake_encoder.query, [card], 1)
    assert fake_encoder.calls == [fake_encoder.query, card.text]


@pytest.mark.parametrize("top_k,cards", [(0, [make_card(1, "source")]), (-1, []), (5, [])])
def test_empty_search_does_not_encode(fake_encoder, top_k, cards):
    assert search(fake_encoder.query, cards, top_k) == []
    assert fake_encoder.calls == []


@pytest.mark.skipif(not os.getenv("KB_EMBEDDING_PATH"), reason="Local embedding artifacts not provisioned")
def test_real_embedding_ranks_a_paraphrase_above_unrelated_shared_words():
    model = encoder(os.environ["KB_EMBEDDING_PATH"])
    query = model.encode("An application matching university students to project teammates")
    relevant = float(model.encode("Find project partners for university coursework") @ query)
    sports = float(model.encode("Track friends sports rankings") @ query)
    domains = float(model.encode("University students request spare domain names") @ query)
    assert relevant > sports + 0.15
    assert relevant > domains + 0.15
