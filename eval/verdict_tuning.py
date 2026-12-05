"""Produce before/after M11 confusion matrices from a labeled JSONL file."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))

from services.m11_verdict.evaluation import confusion_matrix, summary


def evaluate(path: Path, output: Path) -> dict[str, object]:
    rows = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not rows or any(not {"expected", "baseline", "tuned"} <= row.keys() for row in rows):
        raise ValueError("labeled cases must contain expected, baseline, and tuned verdicts")
    result = {
        "cases": len(rows),
        "before": summary(
            confusion_matrix(
                (row["expected"] for row in rows),
                (row["baseline"] for row in rows),
            )
        ),
        "after": summary(
            confusion_matrix(
                (row["expected"] for row in rows),
                (row["tuned"] for row in rows),
            )
        ),
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", type=Path, required=True)
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("eval/results/verdict_tuning.json"),
    )
    args = parser.parse_args()
    print(json.dumps(evaluate(args.cases, args.output), indent=2))
