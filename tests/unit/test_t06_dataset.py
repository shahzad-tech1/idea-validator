import json

import pytest

from fine_tuning import dataset
from fine_tuning.dataset import build_examples
from fine_tuning.evaluate import evaluate


def test_finetuning_draft_dataset_is_deterministic_without_fabricated_reviews() -> None:
    first = build_examples()
    second = build_examples()
    assert first == second
    assert len(first) == 300
    assert sum(example["hand_checked"] for example in first) == 0


def test_cases_and_scorer_citations_use_application_card_ids() -> None:
    cards = dataset.build_cards()
    card_ids = {card.id for card in cards}
    train, validation = dataset.build_splits(cards)
    assert len([row for row in train if row["origin"] == "curated"]) == 60
    for row in train + validation:
        assert row["id"] in card_ids
        payload = json.loads(row["messages"][1]["content"])
        for item in payload.get("listings", []):
            assert item["id"] in card_ids
        for item in payload.get("evidence", []):
            assert item["card_id"] in card_ids


def test_review_gate_requires_scorer_reviews(monkeypatch: pytest.MonkeyPatch) -> None:
    def reviews(rows: list[dict], path: object, kind: str) -> int:
        for row in rows:
            row["hand_checked"] = row["origin"] == "curated"
        return 60

    monkeypatch.setattr(dataset, "apply_reviews", reviews)
    with pytest.raises(ValueError, match="scorer"):
        build_examples(hand_checked=60)


def test_evaluation_counts_invalid_answers_and_requires_complete_predictions() -> None:
    examples = [
        {"id": "a", "messages": [{"content": '{"label":"supported"}'}]},
        {"id": "b", "messages": [{"content": '{"label":"insufficient"}'}]},
    ]
    predictions = [{"id": "a", "response": '{"label": "supported"}'},
                   {"id": "b", "response": "not JSON"}]
    result = evaluate(examples, predictions, unofficial=True)
    assert result["accuracy"] == 0.5
    assert result["invalid_json"] == 1
    with pytest.raises(ValueError, match="cover"):
        evaluate(examples, predictions[:1], unofficial=True)
