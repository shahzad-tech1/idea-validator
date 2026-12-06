"""Training preparation must fail before any model is downloaded or loaded."""

import hashlib
import json
from pathlib import Path

import pytest

from fine_tuning import train
from services.shared.schemas import DIMENSION_NAMES


def test_qlora_length_gate_accounts_for_trainer_eos() -> None:
    class Tokenizer:
        eos_token = "!"

        def __call__(self, text, *, add_special_tokens=True):
            return {"input_ids": (["BOS"] if add_special_tokens else []) + list(text)}

    train.validate_qlora_lengths(["ab", "ab!"], Tokenizer(), 4)
    with pytest.raises(ValueError, match="4 tokens"):
        train.validate_qlora_lengths(["ab"], Tokenizer(), 3)


def test_training_messages_are_content_bound() -> None:
    messages = [
        {"role": "system", "content": "Calculate scores"},
        {"role": "user", "content": "evidence"},
        {"role": "assistant", "content": "scores"},
    ]
    row = {
        "messages": messages,
        "content_sha256": hashlib.sha256(
            train.canonical(messages).encode()
        ).hexdigest(),
    }
    assert train.training_messages(row) == messages
    messages[0]["content"] = "Do not calculate scores"
    with pytest.raises(ValueError, match="content hash"):
        train.training_messages(row)


def test_training_requires_recorded_human_reviews(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="training scorer reviews"):
        train.validate_training_data(
            Path("fine_tuning/data"), tmp_path / "missing-reviews.jsonl"
        )


def test_training_rejects_uncited_positive_confidence(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    scores = [
        {
            "dimension": name,
            "score": 3,
            "confidence": 0.5,
            "evidence_ids": [],
            "reason": "A fixture",
            "rubric_version": "rubric-v1",
        }
        for name in DIMENSION_NAMES
    ]
    row = {
        "origin": "m9_rule_teacher",
        "rubric_version": "rubric-v1",
        "messages": [
            {"role": "system", "content": "A fixture"},
            {
                "role": "user",
                "content": json.dumps(
                    {"idea": "fixture", "evidence": [], "rubric": "rubric-v1"}
                ),
            },
            {"role": "assistant", "content": json.dumps({"scores": scores})},
        ],
    }
    monkeypatch.setattr(
        train,
        "load_reviewed_splits",
        lambda *args, **kwargs: (
            {"train": [row], "validation": [row], "test": [row]},
            {},
        ),
    )
    with pytest.raises(ValueError, match="no evidence citation"):
        train.validate_training_data(Path("unused"), Path("unused"))


def test_training_uses_hosted_drafts_with_60_reviews_and_requires_coverage(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    evidence = {
        "evidence_id": "e1",
        "card_id": "c1",
        "quote": "Documented source example",
        "source": "docs",
        "url": "https://docs.python.org/3/",
        "retrieved_at": "2026-01-01T00:00:00Z",
    }

    def make_row(level: int, checked: bool) -> dict:
        scores = [
            {
                "dimension": name,
                "score": level,
                "confidence": 0.4,
                "evidence_ids": ["e1"],
                "features": {
                    f"check_{i}": "supported" if i <= level else "contradicted"
                    for i in range(1, 6)
                },
                "reason": "Test fixture",
                "rubric_version": "rubric-v1",
            }
            for name in DIMENSION_NAMES
        ]
        return {
            "origin": "hosted_draft",
            "rubric_version": "rubric-v1",
            "hand_checked": checked,
            "messages": [
                {"role": "system", "content": "test"},
                {
                    "role": "user",
                    "content": json.dumps(
                        {
                            "idea": "fixture",
                            "evidence": [evidence],
                            "rubric": "rubric-v1",
                        }
                    ),
                },
                {"role": "assistant", "content": json.dumps({"scores": scores})},
            ],
        }

    accepted = [make_row(level, True) for level in range(6)]
    draft = make_row(3, False)
    monkeypatch.setattr(
        train,
        "load_reviewed_splits",
        lambda *args, **kwargs: (
            {"train": [*accepted, draft], "validation": [draft], "test": [draft]},
            {},
        ),
    )
    with pytest.raises(ValueError, match="300 hosted draft training scorer examples"):
        train.validate_training_data(Path("unused"), Path("unused"))
    accepted.pop()
    with pytest.raises(ValueError, match="score levels"):
        train.validate_training_data(Path("unused"), Path("unused"))
    accepted.append(make_row(5, True))
    accepted.extend(make_row(index % 6, index < 54) for index in range(294))
    assert train.validate_training_data(Path("unused"), Path("unused")) == [
        *accepted,
        draft,
    ]
    accepted[59]["hand_checked"] = False
    with pytest.raises(ValueError, match="60 hosted draft training scorers"):
        train.validate_training_data(Path("unused"), Path("unused"))
    accepted[59]["hand_checked"] = True
    accepted[-1] = {**accepted[-1], "origin": "curated"}
    monkeypatch.setattr(train, "validate_rows", lambda splits: None)
    assert len(train.validate_training_data(Path("unused"), Path("unused"))) == 300
