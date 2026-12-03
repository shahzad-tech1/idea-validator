"""Training preparation must fail before any model is downloaded or loaded."""

import json
from pathlib import Path

import pytest

from fine_tuning import train
from services.shared.schemas import DIMENSION_NAMES


def test_training_requires_recorded_human_reviews(tmp_path: Path) -> None:
    with pytest.raises(ValueError, match="training scorer reviews"):
        train.validate_training_data(Path("fine_tuning/data"), tmp_path / "missing-reviews.jsonl")


def test_training_rejects_uncited_positive_confidence(monkeypatch: pytest.MonkeyPatch) -> None:
    scores = [{"dimension": name, "score": 3, "confidence": 0.5, "evidence_ids": [],
               "reason": "A fixture", "rubric_version": "rubric-v1"} for name in DIMENSION_NAMES]
    row = {"origin": "m9_rule_teacher", "rubric_version": "rubric-v1", "messages": [
        {"role": "system", "content": "A fixture"},
        {"role": "user", "content": json.dumps({"idea": "fixture", "evidence": [], "rubric": "rubric-v1"})},
        {"role": "assistant", "content": json.dumps({"scores": scores})},
    ]}
    monkeypatch.setattr(train, "load_reviewed_splits", lambda *args, **kwargs: (
        {"train": [row], "validation": [row], "test": [row]}, {}))
    with pytest.raises(ValueError, match="no evidence citation"):
        train.validate_training_data(Path("unused"), Path("unused"))


def test_training_uses_only_accepted_rows_and_requires_score_coverage(monkeypatch: pytest.MonkeyPatch) -> None:
    evidence = {"evidence_id": "e1", "card_id": "c1", "quote": "Documented source example",
                "source": "docs", "url": "https://docs.python.org/3/", "retrieved_at": "2026-01-01T00:00:00Z"}
    def make_row(level: int, checked: bool) -> dict:
        scores = [{"dimension": name, "score": level, "confidence": 0.5, "evidence_ids": ["e1"],
                   "reason": "Test fixture", "rubric_version": "rubric-v1"} for name in DIMENSION_NAMES]
        return {"origin": "m9_rule_teacher", "rubric_version": "rubric-v1", "hand_checked": checked,
                "messages": [{"role": "system", "content": "test"},
                             {"role": "user", "content": json.dumps({"idea": "fixture", "evidence": [evidence], "rubric": "rubric-v1"})},
                             {"role": "assistant", "content": json.dumps({"scores": scores})}]}
    accepted = [make_row(level, True) for level in range(6)]
    draft = make_row(3, False)
    monkeypatch.setattr(train, "load_reviewed_splits", lambda *args, **kwargs: (
        {"train": [*accepted, draft], "validation": [draft], "test": [draft]}, {}))
    assert train.validate_training_data(Path("unused"), Path("unused")) == accepted
    accepted.pop()
    with pytest.raises(ValueError, match="score levels"):
        train.validate_training_data(Path("unused"), Path("unused"))
