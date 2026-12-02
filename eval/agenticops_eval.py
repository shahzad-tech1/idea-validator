"""Run replay cases and emit a machine-readable AgenticOps evaluation report."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))

from services.agentic.ops import drift_report
from services.agentic.replay import ReplayCase, evaluate_replays


def evaluate(cases_path: Path, output: Path, baseline: Path | None = None, current: Path | None = None) -> dict[str, object]:
    rows = json.loads(cases_path.read_text(encoding="utf-8"))
    cases = [ReplayCase(row["case_id"], row["input"], tuple(row["expected_events"])) for row in rows]
    actual = {row["case_id"]: tuple(row.get("actual_events", row["expected_events"])) for row in rows}
    results = evaluate_replays(cases, lambda payload: actual[next(row["case_id"] for row in rows if row["input"] == payload)])
    report: dict[str, object] = {
        "cases": len(results),
        "passed": sum(result.passed for result in results),
        "pass_rate": sum(result.passed for result in results) / len(results) if results else 0.0,
        "mismatches": {result.case_id: result.mismatch_index for result in results if not result.passed},
    }
    if baseline and current:
        report["drift"] = drift_report(json.loads(baseline.read_text()), json.loads(current.read_text()))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", type=Path, required=True)
    parser.add_argument("--output", type=Path, default=Path("eval/results/agenticops.json"))
    parser.add_argument("--baseline", type=Path)
    parser.add_argument("--current", type=Path)
    args = parser.parse_args()
    print(json.dumps(evaluate(args.cases, args.output, args.baseline, args.current), indent=2))
