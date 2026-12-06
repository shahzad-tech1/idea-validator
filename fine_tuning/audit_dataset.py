"""Run mechanical checks on every draft; semantic review remains human work."""

from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path

from fine_tuning.dataset import FT, SCORER_ORIGINS, build_cards, load_reviewed_splits
from fine_tuning.train import validate_rows


def audit(data_dir: Path, reviews: Path) -> dict:
    splits, coverage = load_reviewed_splits(data_dir, reviews)
    issues = []
    score_distribution: Counter[str] = Counter()
    confidence_distribution: Counter[str] = Counter()
    origins: Counter[str] = Counter()
    sources = {card.id: card.source for card in build_cards()}
    split_distributions = {}
    dimension_coverage: dict[str, dict[str, Counter[str]]] = {}
    for split, rows in splits.items():
        split_distributions[split] = {
            "sources": dict(Counter(sources.get(row["id"], "unknown") for row in rows)),
            "origins": dict(Counter(row.get("origin", "unknown") for row in rows)),
        }
        dimension_coverage[split] = {}
        for row in rows:
            origins[row.get("origin", "unknown")] += 1
            try:
                validate_rows({split: [row]})
                if row["origin"] in SCORER_ORIGINS:
                    answer = json.loads(row["messages"][-1]["content"])
                    has_evidence = bool(
                        json.loads(row["messages"][1]["content"]).get("evidence")
                    )
                    for score in answer["scores"]:
                        score_distribution[str(score["score"])] += 1
                        confidence_distribution[str(score["confidence"])] += 1
                        counts = dimension_coverage[split].setdefault(
                            score["dimension"], Counter()
                        )
                        counts["total"] += 1
                        counts["assessed"] += int(score["confidence"] > 0)
                        counts["abstained"] += int(score["confidence"] == 0)
                        counts["positive_confidence_cited"] += int(
                            score["confidence"] > 0 and bool(score["evidence_ids"])
                        )
                        counts["evidence_present_rows"] += int(has_evidence)
            except (ValueError, TypeError, KeyError) as exc:
                issues.append(
                    {"split": split, "example_id": row.get("id"), "error": str(exc)}
                )
    return {
        "coverage": coverage,
        "origins": dict(origins),
        "mechanical_issues": issues,
        "split_distributions": split_distributions,
        "dimension_coverage": dimension_coverage,
        "dimension_coverage_definition": "assessed means confidence > 0; abstained means confidence = 0; evidence presence is measured on the input row",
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
    args.output.write_text(
        json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    if report["mechanical_issues"]:
        raise SystemExit("dataset audit found mechanical issues")


if __name__ == "__main__":
    main()
