import json
from pathlib import Path

import pytest

from fine_tuning.dataset import (
    jsonl,
    load_reviewed_splits,
    training_row,
    validate_splits,
)


def row(key: str, text: str) -> dict:
    return training_row(
        key,
        "m9_rule_teacher",
        [
            {"role": "system", "content": "test"},
            {"role": "user", "content": json.dumps({"claim": text})},
            {"role": "assistant", "content": "{}"},
        ],
    )


def test_leakage_and_content_hash_are_checked() -> None:
    first = row("a", "a calendar for university students")
    other = row("b", "a calendar for university student")
    with pytest.raises(ValueError, match="near duplicate"):
        validate_splits({"train": [first], "test": [other]})
    first["content_sha256"] = "fake"
    with pytest.raises(ValueError, match="content hash"):
        validate_splits({"train": [first]})


def test_review_flags_alone_do_not_satisfy_gate(tmp_path: Path) -> None:
    for split, text in (
        ("train", "tools for classroom teachers"),
        ("validation", "automated ocean surveys"),
        ("test", "manufacturing process planning"),
    ):
        item = row(split, text)
        item["hand_checked"] = True
        (tmp_path / f"{split}.jsonl").write_bytes(jsonl([item]))
    with pytest.raises(ValueError, match="training scorer reviews"):
        load_reviewed_splits(tmp_path, tmp_path / "missing", min_train_scorer_reviews=1)
    splits, coverage = load_reviewed_splits(tmp_path, tmp_path / "missing")
    assert not splits["test"][0]["hand_checked"]
    assert coverage["test"]["reviewed"] == 0


def test_content_bound_review_is_checked(tmp_path: Path) -> None:
    items = [
        row("train", "tools for classroom teachers"),
        row("validation", "automated ocean surveys"),
        row("test", "manufacturing process planning"),
    ]
    for item in items:
        (tmp_path / f"{item['id']}.jsonl").write_bytes(jsonl([item]))
    review = {
        "example_id": "train",
        "content_sha256": items[0]["content_sha256"],
        "reviewer_kind": "human",
        "reviewer": "reviewer",
        "note": "checked",
        "decision": "accepted",
        "reviewed_on": "2026-01-01",
        "attestation_ref": "record-1",
    }
    path = tmp_path / "reviews.jsonl"
    path.write_bytes(jsonl([review]))
    _, coverage = load_reviewed_splits(tmp_path, path, min_train_scorer_reviews=1)
    assert coverage["train"]["scorer_reviewed"] == 1
    review["content_sha256"] = "stale"
    path.write_bytes(jsonl([review]))
    with pytest.raises(ValueError, match="stale"):
        load_reviewed_splits(tmp_path, path)


def test_rejected_review_is_recorded_but_not_accepted(tmp_path: Path) -> None:
    items = [
        row("train", "classroom teaching tools"),
        row("validation", "ocean surveys"),
        row("test", "manufacturing planning"),
    ]
    for item in items:
        (tmp_path / f"{item['id']}.jsonl").write_bytes(jsonl([item]))
    review = {
        "example_id": "train",
        "content_sha256": items[0]["content_sha256"],
        "reviewer_kind": "human",
        "reviewer": "reviewer",
        "note": "unsupported",
        "decision": "rejected",
        "reviewed_on": "2026-01-01",
        "attestation_ref": "record-1",
    }
    path = tmp_path / "reviews.jsonl"
    path.write_bytes(jsonl([review]))
    splits, coverage = load_reviewed_splits(tmp_path, path)
    assert splits["train"][0]["review_decision"] == "rejected"
    assert coverage["train"]["scorer_reviewed"] == 0
    with pytest.raises(ValueError, match="training scorer"):
        load_reviewed_splits(tmp_path, path, min_train_scorer_reviews=1)


def test_shared_evidence_is_leakage() -> None:
    first, second = row("a", "classroom learning"), row("b", "manufacturing tools")
    for item, card in ((first, "id1"), (second, "id2")):
        item["messages"][1]["content"] = json.dumps(
            {
                "claim": item["id"],
                "evidence": [{"card_id": card, "url": "https://example.com/source/"}],
            }
        )
        from hashlib import sha256

        from fine_tuning.dataset import canonical

        item["content_sha256"] = sha256(
            canonical(item["messages"]).encode()
        ).hexdigest()
    with pytest.raises(ValueError, match="shared evidence"):
        validate_splits({"train": [first], "test": [second]})
