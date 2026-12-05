import json
from hashlib import sha256

import pytest

from fine_tuning import dataset
from fine_tuning.audit_dataset import audit
from fine_tuning.dataset import build_examples
from fine_tuning.evaluate import evaluate


def test_expansion_preserves_held_out_and_is_deterministic() -> None:
    cards = dataset.build_cards()
    splits = dataset.build_expanded_splits(cards)
    again = dataset.build_expanded_splits(list(reversed(cards)))
    assert splits == again
    assert {name: len(rows) for name, rows in splits.items()} == {
        "train": 360,
        "validation": 30,
        "test": 60,
    }
    for name in ("validation", "test"):
        assert (
            sha256(dataset.jsonl(splits[name])).hexdigest()
            == dataset.BASELINE_HASHES[name]
        )
    assert len({row["id"] for rows in splits.values() for row in rows}) == 450
    assert sum(row["origin"] == "m9_rule_teacher" for row in splits["train"]) == 300
    assert all(
        json.loads(row["messages"][1]["content"])["evidence"]
        for row in splits["train"]
        if row["origin"] == "m9_rule_teacher"
    )
    by_id = {card.id: card for card in cards}
    baseline = dataset.build_three_splits(cards)
    baseline_ids = {row["id"] for rows in baseline.values() for row in rows}
    added = [
        by_id[row["id"]] for row in splits["train"] if row["id"] not in baseline_ids
    ]
    previous = [
        by_id[row["id"]]
        for name, rows in splits.items()
        for row in rows
        if row["id"] not in {card.id for card in added}
    ]
    for index, card in enumerate(added):
        for other in previous + added[:index]:
            assert card.name.strip().lower() != other.name.strip().lower()
            assert not dataset.near_duplicate(
                card.summary.lower(), other.summary.lower()
            )


def test_leakage_checks_target_url_without_evidence(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(
        dataset,
        "metadata_urls",
        lambda: {
            "a": "https://example.com/item/",
            "b": "https://example.com/item#part",
        },
    )

    def row(identifier: str, claim: str) -> dict:
        return dataset.training_row(
            identifier,
            "curated",
            [
                {"role": "system", "content": "system"},
                {
                    "role": "user",
                    "content": json.dumps({"claim": claim, "listings": []}),
                },
                {"role": "assistant", "content": "{}"},
            ],
        )

    with pytest.raises(ValueError, match="shared evidence"):
        dataset.validate_splits(
            {
                "train": [row("a", "first unrelated claim")],
                "test": [row("b", "second different idea")],
            }
        )


def test_expansion_refuses_changed_baseline(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setitem(dataset.BASELINE_HASHES, "test", "0" * 64)
    with pytest.raises(ValueError, match="baseline test changed"):
        dataset.build_expanded_splits(dataset.build_cards())


def test_audit_reports_dimension_and_evidence_coverage() -> None:
    report = audit(
        dataset.FT / "data/t06-scorer-300-evidence", dataset.FT / "reviews/human.jsonl"
    )
    coverage = report["dimension_coverage"]["train"]
    assert len(coverage) == 6
    for counts in coverage.values():
        assert counts == {
            "total": 300,
            "assessed": 0,
            "abstained": 300,
            "positive_confidence_cited": 0,
            "evidence_present_rows": 300,
        }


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
    predictions = [
        {"id": "a", "response": '{"label": "supported"}'},
        {"id": "b", "response": "not JSON"},
    ]
    result = evaluate(examples, predictions, unofficial=True)
    assert result["accuracy"] == 0.5
    assert result["invalid_json"] == 1
    with pytest.raises(ValueError, match="cover"):
        evaluate(examples, predictions[:1], unofficial=True)
