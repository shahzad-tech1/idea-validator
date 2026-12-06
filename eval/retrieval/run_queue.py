"""Run the website's in-process retrieval path over the human labelling queue."""

from __future__ import annotations

import csv
import hashlib
import json
import os
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))

from services.shared.schemas import SearchRequest  # noqa: E402
from services.workflow_providers import search_cards  # noqa: E402

OUT = ROOT / "eval" / "retrieval"
QUERY_FIELDS = ["query_id", "query_text", "intended_niche", "author", "authored_by_human", "notes"]
LABEL_FIELDS = [
    "query_id", "rank", "mode", "evidence_id", "source", "url", "quote",
    "human_label", "labeller", "labelled_at", "ai_suggested_label", "ai_suggestion_rationale",
]
MANUAL_FIELDS = [
    "query_id", "query_text", "intended_niche", "rank", "mode", "evidence_id", "source", "url", "quote",
    "human_label", "labeller", "labelled_at",
]


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _commit() -> str:
    return subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()


def _timestamp(path: Path) -> str:
    """Use an input-derived timestamp so repeated runs are byte-identical."""
    return datetime.fromtimestamp(path.stat().st_mtime, UTC).isoformat().replace("+00:00", "Z")


def _run_mode(queries: list[dict[str, str]], mode: str, kb: Path) -> list[dict[str, str]]:
    previous = os.environ.get("KB_EMBEDDING_PATH")
    os.environ["KB_CARDS_PATH"] = str(kb)
    if mode == "semantic":
        os.environ["KB_EMBEDDING_PATH"] = "D:/SCD_Retrieval_Model"
    else:
        os.environ.pop("KB_EMBEDDING_PATH", None)
    rows: list[dict[str, str]] = []
    try:
        for query in queries:
            response = search_cards(SearchRequest(query=query["query_text"], top_k=10))
            for rank, result in enumerate(response.results, 1):
                rows.append({
                    "query_id": query["query_id"], "rank": str(rank), "mode": mode,
                    "evidence_id": result.evidence_id, "source": result.source,
                    "url": result.url, "quote": result.quote, "human_label": "",
                    "labeller": "", "labelled_at": "", "ai_suggested_label": "",
                    "ai_suggestion_rationale": "",
                })
    finally:
        if previous is None:
            os.environ.pop("KB_EMBEDDING_PATH", None)
        else:
            os.environ["KB_EMBEDDING_PATH"] = previous
    return rows


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    query_path = OUT / "queries.csv"
    kb = ROOT / "data" / "kb" / "cards.jsonl"
    with query_path.open(newline="", encoding="utf-8") as stream:
        queries = list(csv.DictReader(stream))
    if not queries or list(queries[0]) != QUERY_FIELDS or len(queries) != 25:
        raise SystemExit("queries.csv must contain the required six columns and 25 candidates")
    modes = ["lexical"]
    mode_errors: dict[str, str] = {}
    if Path("D:/SCD_Retrieval_Model").exists():
        modes.append("semantic")
    rows: list[dict[str, str]] = []
    for mode in modes:
        try:
            rows.extend(_run_mode(queries, mode, kb))
        except (ImportError, OSError, ValueError) as error:
            if mode == "lexical":
                raise
            mode_errors[mode] = f"{type(error).__name__}: {error}"
    rows.sort(key=lambda row: (row["query_id"], row["mode"], int(row["rank"])))
    with (OUT / "label_queue.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=LABEL_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    with (OUT / "manual_label_queue.csv").open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=MANUAL_FIELDS, lineterminator="\n")
        writer.writeheader()
        query_by_id = {query["query_id"]: query for query in queries}
        manual_rows = []
        for row in rows:
            context = query_by_id[row["query_id"]]
            manual_rows.append({
                **{field: row[field] for field in LABEL_FIELDS if field in MANUAL_FIELDS},
                "query_text": context["query_text"],
                "intended_niche": context["intended_niche"],
            })
        writer.writerows(manual_rows)
    manifest = {
        "commit_sha": _commit(), "kb_file": str(kb.relative_to(ROOT)).replace("\\", "/"),
        "kb_sha256": _sha256(kb), "modes": sorted({row["mode"] for row in rows}),
        "requested_modes": modes, "mode_errors": mode_errors, "top_k": 10,
        "timestamp": _timestamp(kb), "query_count": len(queries), "result_count": len(rows),
    }
    (OUT / "run_manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    print(f"wrote {len(rows)} results across {len({row['mode'] for row in rows})} mode(s); requested {', '.join(modes)}")


if __name__ == "__main__":
    main()
