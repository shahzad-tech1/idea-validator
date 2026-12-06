"""Score human-only retrieval labels; AI suggestions are deliberately ignored."""

from __future__ import annotations

import argparse
import csv
import json
import math
from collections import defaultdict
from pathlib import Path


def _label(row: dict[str, str]) -> int:
    value = row.get("human_label", "").strip()
    if value not in {"0", "1", "2"}:
        raise ValueError("human_label must be blank or 0, 1, or 2")
    return int(value)


def _dcg(labels: list[int]) -> float:
    return sum((2**label - 1) / math.log2(index + 2) for index, label in enumerate(labels))


def score(queries_path: Path, labels_path: Path) -> dict:
    with queries_path.open(newline="", encoding="utf-8") as stream:
        queries = {row["query_id"]: row for row in csv.DictReader(stream)}
    with labels_path.open(newline="", encoding="utf-8") as stream:
        labels = list(csv.DictReader(stream))
    authors = {query_id for query_id, row in queries.items() if row["authored_by_human"].strip().lower() == "yes"}
    if len(authors) < 20:
        raise RuntimeError(f"INCOMPLETE: {len(authors)}/20 human queries")
    groups: dict[tuple[str, str], list[dict[str, str]]] = defaultdict(list)
    for row in labels:
        if row["query_id"] not in authors:
            continue
        if row["human_label"].strip():
            _label(row)
            groups[(row["query_id"], row["mode"])].append(row)
    if len({query_id for query_id, _ in groups}) < 20:
        raise RuntimeError(f"INCOMPLETE: {len({query_id for query_id, _ in groups})}/20 human queries")
    for rows in groups.values():
        rows.sort(key=lambda row: int(row["rank"]))
    def per_query(rows: list[dict[str, str]]) -> dict[str, float | int]:
        labels10 = [_label(row) for row in rows[:10]]
        relevant_pool = sum(_label(row) == 2 for row in rows)
        return {
            "precision_at_5": sum(label == 2 for label in labels10[:5]) / 5,
            "precision_at_10": sum(label == 2 for label in labels10) / 10,
            "recall_at_10": sum(label == 2 for label in labels10) / relevant_pool if relevant_pool else 0.0,
            "partial_at_10": sum(label == 1 for label in labels10),
            "ndcg_at_10": _dcg(labels10) / _dcg(sorted(labels10, reverse=True)) if any(labels10) else 0.0,
            "mrr": next((1 / index for index, label in enumerate(labels10, 1) if label == 2), 0.0),
            "relevant_pool": relevant_pool,
        }
    by_mode: dict[str, dict] = {}
    for mode in sorted({mode for _, mode in groups}):
        mode_groups = {query_id: rows for (query_id, group_mode), rows in groups.items() if group_mode == mode}
        values = [per_query(rows) for rows in mode_groups.values()]
        source: dict[str, dict[str, int]] = {}
        for rows in mode_groups.values():
            for row in rows[:10]:
                bucket = source.setdefault(row["source"], {"labelled": 0, "relevant": 0, "partial": 0})
                bucket["labelled"] += 1
                bucket["relevant"] += _label(row) == 2
                bucket["partial"] += _label(row) == 1
        by_mode[mode] = {
            "query_count": len(values),
            "macro": {key: sum(float(value[key]) for value in values) / len(values) for key in (
                "precision_at_5", "precision_at_10", "recall_at_10", "ndcg_at_10", "mrr")},
            "partial_at_10_total": sum(int(value["partial_at_10"]) for value in values),
            "per_source_top10": source,
        }
    return {
        "schema_version": 1,
        "human_query_count": len(authors),
        "relevant_label": 2,
        "partial_label": 1,
        "metrics_use_only_human_label": True,
        "recall_definition": "Recall@10 denominator is relevant (label 2) items in each query's human-labelled pooled results; unjudged corpus items are outside the pool.",
        "by_mode": by_mode,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--queries", type=Path, default=Path("eval/retrieval/queries.csv"))
    parser.add_argument("--labels", type=Path, default=Path("eval/retrieval/label_queue.csv"))
    parser.add_argument("--output", type=Path, default=Path("eval/retrieval/metrics.json"))
    args = parser.parse_args()
    try:
        result = score(args.queries, args.labels)
    except (OSError, ValueError, RuntimeError) as error:
        print(error)
        raise SystemExit(1) from error
    args.output.write_text(json.dumps(result, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {args.output}")


if __name__ == "__main__":
    main()
