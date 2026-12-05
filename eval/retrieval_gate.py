"""Run the deterministic retrieval benchmark and fail below its thresholds."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))

from services.knowledge.fixture import evaluation_fixture
from services.knowledge.retrieval import HybridRetriever


def evaluate(
    cases_path: Path, min_recall: float, min_citation_rate: float, output: Path
) -> dict[str, float | int]:
    cases = [
        json.loads(line)
        for line in cases_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    retriever = HybridRetriever(evaluation_fixture())
    hits = [retriever.search(case["query"], top_k=5) for case in cases]
    recall = sum(
        bool(
            result
            and any(hit.card.source in case["relevant_sources"] for hit in result)
        )
        for case, result in zip(cases, hits, strict=True)
    ) / len(cases)
    citations = sum(
        bool(result)
        and all(hit.evidence.card_id and hit.evidence.url for hit in result)
        for result in hits
    ) / len(cases)
    result = {
        "queries": len(cases),
        "recall_at_5": recall,
        "citation_rate": citations,
        "min_recall_at_5": min_recall,
        "min_citation_rate": min_citation_rate,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    if recall < min_recall or citations < min_citation_rate:
        raise SystemExit("retrieval quality gate failed")
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--cases", type=Path, required=True)
    parser.add_argument("--min-recall-at-k", type=float, default=0.8)
    parser.add_argument("--min-citation-rate", type=float, default=0.95)
    parser.add_argument(
        "--output", type=Path, default=Path("eval/results/retrieval.json")
    )
    args = parser.parse_args()
    print(
        json.dumps(
            evaluate(
                args.cases, args.min_recall_at_k, args.min_citation_rate, args.output
            ),
            indent=2,
        )
    )
