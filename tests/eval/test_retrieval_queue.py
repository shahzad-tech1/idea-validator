from __future__ import annotations

import csv
from pathlib import Path

import pytest

from eval.retrieval.score_labels import score

FIELDS = [
    "query_id", "rank", "mode", "evidence_id", "source", "url", "quote",
    "human_label", "labeller", "labelled_at", "ai_suggested_label", "ai_suggestion_rationale",
]


def _fixture(tmp_path: Path, human_queries: int = 20, with_human_labels: bool = True) -> tuple[Path, Path]:
    queries = tmp_path / "queries.csv"
    labels = tmp_path / "labels.csv"
    with queries.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=["query_id", "query_text", "intended_niche", "author", "authored_by_human", "notes"])
        writer.writeheader()
        for index in range(20):
            writer.writerow({"query_id": f"q{index}", "query_text": "music tools", "intended_niche": "Music", "author": "student" if index < human_queries else "codex-draft", "authored_by_human": "yes" if index < human_queries else "no", "notes": ""})
    with labels.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=FIELDS)
        writer.writeheader()
        for index in range(20):
            writer.writerow({"query_id": f"q{index}", "rank": "1", "mode": "lexical", "evidence_id": f"e{index}", "source": "hackernews", "url": "https://news.ycombinator.com/item?id=1", "quote": "music", "human_label": "2" if with_human_labels and index < human_queries else "", "labeller": "student", "labelled_at": "2026-12-06", "ai_suggested_label": "2", "ai_suggestion_rationale": "AI only"})
    return queries, labels


def test_scorer_refuses_ai_labels_and_fewer_than_twenty(tmp_path: Path) -> None:
    queries, labels = _fixture(tmp_path, human_queries=19, with_human_labels=False)
    with pytest.raises(RuntimeError, match="INCOMPLETE: 19/20"):
        score(queries, labels)
    queries, labels = _fixture(tmp_path, human_queries=20, with_human_labels=False)
    with pytest.raises(RuntimeError, match="INCOMPLETE: 0/20"):
        score(queries, labels)


def test_metric_arithmetic_fixture(tmp_path: Path) -> None:
    queries, labels = _fixture(tmp_path, human_queries=20)
    result = score(queries, labels)
    metrics = result["by_mode"]["lexical"]["macro"]
    assert metrics["precision_at_5"] == pytest.approx(0.2)
    assert metrics["precision_at_10"] == pytest.approx(0.1)
    assert metrics["recall_at_10"] == pytest.approx(1.0)
    assert metrics["mrr"] == pytest.approx(1.0)


def test_csv_schema_and_no_metrics_on_incomplete(tmp_path: Path) -> None:
    queries, labels = _fixture(tmp_path, human_queries=19)
    with labels.open(newline="", encoding="utf-8") as stream:
        assert list(csv.DictReader(stream))[0].keys() == set(FIELDS)
    output = tmp_path / "metrics.json"
    with pytest.raises(RuntimeError):
        score(queries, labels)
    assert not output.exists()
