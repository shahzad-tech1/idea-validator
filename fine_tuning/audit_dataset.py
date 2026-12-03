"""Run mechanical checks on every draft; semantic review remains human work."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from fine_tuning.dataset import FT, load_reviewed_splits
from fine_tuning.train import validate_rows


def audit(data_dir: Path, reviews: Path) -> dict:
    splits, coverage = load_reviewed_splits(data_dir, reviews)
    issues = []
    score_distribution: Counter[str] = Counter()
    confidence_distribution: Counter[str] = Counter()
    origins: Counter[str] = Counter()
    for split, rows in splits.items():
        for row in rows:
            origins[row.get("origin", "unknown")] += 1
            try:
                validate_rows({split: [row]})
                if row["origin"] == "m9_rule_teacher":
                    answer = json.loads(row["messages"][-1]["content"])
                    for score in answer["scores"]:
                        score_distribution[str(score["score"])] += 1
                        confidence_distribution[str(score["confidence"])] += 1
            except (ValueError, TypeError, KeyError) as exc:
                issues.append({"split": split, "example_id": row.get("id"), "error": str(exc)})
    return {
        "coverage": coverage, "origins": dict(origins), "mechanical_issues": issues,
        "score_distribution": dict(score_distribution),
        "confidence_distribution": dict(confidence_distribution),
        "semantic_review": "required for every example; citation membership is not entailment",
        "leakage_limit": "lexical similarity and shared evidence checks do not prove semantic independence",
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", type=Path, default=FT / "data")
    parser.add_argument("--reviews", type=Path, default=FT / "reviews/human.jsonl")
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    if args.output.exists():
        parser.error("output exists; choose a new file")
    report = audit(args.data_dir, args.reviews)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if report["mechanical_issues"]:
        raise SystemExit("dataset audit found mechanical issues")


if __name__ == "__main__":
    main()
