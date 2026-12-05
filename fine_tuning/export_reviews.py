"""Create content-bound, read-only review packets from validated dataset splits."""

import argparse
import json
from collections import Counter
from hashlib import sha256
from pathlib import Path
from urllib.parse import urlsplit

from fine_tuning.dataset import FT, ROOT, SCORER_ORIGINS, jsonl, load_reviewed_splits


def tags(row: dict) -> set[str]:
    """Describe only characteristics actually present in the proposed example."""
    payload = json.loads(row["messages"][1]["content"])
    answer = json.loads(row["messages"][-1]["content"])
    result = {"origin:" + str(row.get("origin", "unknown"))}
    for evidence in payload.get("evidence", []) + payload.get("listings", []):
        source = evidence.get("source") or urlsplit(evidence.get("url", "")).hostname
        if source:
            result.add("source:" + str(source))
    if not (payload.get("evidence") or payload.get("listings")):
        result.add("evidence:none")
    if payload.get("dimension"):
        result.add("claim_dimension:" + str(payload["dimension"]))
    if answer.get("label"):
        result.add("label:" + str(answer["label"]))
    for score in answer.get("scores", []):
        if isinstance(score, dict):
            result.add(
                "score:" + str(score.get("dimension")) + ":" + str(score.get("score"))
            )
            if score.get("confidence") == 0 and not score.get("evidence_ids"):
                result.add("abstention:present")
    return result


def select(rows: list[dict], limit: int | None) -> list[dict]:
    """Balance observed tags greedily; hash order makes ties reproducible."""
    if limit is None:
        return list(rows)
    if limit < 1:
        raise ValueError("limit must be positive")
    candidates = [(row, tags(row)) for row in rows]
    counts: Counter = Counter()
    selected = []
    while candidates and len(selected) < limit:
        index = min(
            range(len(candidates)),
            key=lambda i: (
                sum(counts[t] for t in candidates[i][1])
                / max(len(candidates[i][1]), 1),
                sha256(candidates[i][0]["id"].encode()).hexdigest(),
            ),
        )
        row, row_tags = candidates.pop(index)
        selected.append(row)
        counts.update(row_tags)
    return selected


def export(rows: list[dict], split: str) -> list[dict]:
    return [
        {
            "split": split,
            "example_id": row["id"],
            "content_sha256": row["content_sha256"],
            "origin": row["origin"],
            "rubric_version": row.get("rubric_version"),
            "input": json.loads(row["messages"][1]["content"]),
            "proposed_answer": json.loads(row["messages"][-1]["content"]),
            "reviewed": bool(row["hand_checked"]),
            "review_decision": row.get("review_decision"),
            "selection_tags": sorted(tags(row)),
        }
        for row in rows
    ]


def markdown(rows: list[dict], split: str, rubric_path: Path, rubric: str) -> bytes:
    def block(value: object) -> str:
        # Indented blocks prevent source text from becoming active Markdown/HTML.
        return "\n".join("    " + line for line in str(value).splitlines())

    lines = [
        f"# Human review packet: {split}",
        "",
        "Drafts only. A packet is not a review or approval. Inspect each source "
        "and the exact excerpt, then evaluate every reason, citation, score and confidence.",
        "",
        "Accept only a correct answer; reject an incorrect answer; defer unresolved items; correct in a new "
        "dataset copy and review the new content hash. See fine_tuning/HUMAN_REVIEW.md.",
        "",
        "A zero-confidence, uncited score can represent abstention, not a low score. "
        "If anchors are absent or inadequate, do not invent them.",
        "",
        f"## Rubric supplied ({rubric_path.as_posix()})",
        "",
        block(rubric),
        "",
    ]
    for row in rows:
        lines.extend(
            [
                "## Example",
                "",
                block(
                    json.dumps(
                        {
                            k: row[k]
                            for k in (
                                "example_id",
                                "content_sha256",
                                "origin",
                                "rubric_version",
                                "reviewed",
                                "review_decision",
                                "selection_tags",
                            )
                        },
                        indent=2,
                        ensure_ascii=False,
                    )
                ),
                "",
                "### Input and source evidence",
                "",
                block(json.dumps(row["input"], indent=2, ensure_ascii=False)),
                "",
                "### Proposed answer: scores, checks and citations",
                "",
            ]
        )
        answer = row["proposed_answer"]
        if isinstance(answer.get("scores"), list):
            for index, score in enumerate(answer["scores"], 1):
                lines.extend(
                    [
                        f"#### Score {index}",
                        "",
                        block(json.dumps(score, indent=2, ensure_ascii=False)),
                        "",
                        "Check score, reason, confidence, checks and cited evidence: __________",
                        "",
                    ]
                )
            remainder = {key: value for key, value in answer.items() if key != "scores"}
            lines.extend(
                [
                    "#### Other answer fields",
                    "",
                    block(json.dumps(remainder, indent=2, ensure_ascii=False)),
                    "",
                ]
            )
        else:
            lines.extend([block(json.dumps(answer, indent=2, ensure_ascii=False)), ""])
        lines.extend(
            [
                "Decision: __________  Reviewer: __________  Date: __________",
                "",
                "Reason / corrections / attestation reference: ____________________",
                "",
            ]
        )
    return ("\n".join(lines) + "\n").encode("utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-dir", type=Path, default=FT / "data")
    parser.add_argument("--reviews", type=Path, default=FT / "reviews/human.jsonl")
    parser.add_argument(
        "--split", choices=("train", "validation", "test"), required=True
    )
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--format", choices=("jsonl", "markdown"), default="jsonl")
    parser.add_argument(
        "--rubric",
        type=Path,
        default=ROOT / "rubrics/rubric-v1-proposed.md",
        help="rubric or anchor document to include in Markdown packets",
    )
    parser.add_argument(
        "--limit",
        type=int,
        help="select up to this many examples, balancing observed characteristics",
    )
    parser.add_argument(
        "--scorer-only",
        action="store_true",
        help="select scorer examples, including hosted drafts",
    )
    parser.add_argument(
        "--hosted-only", action="store_true", help="select only hosted-model drafts"
    )
    parser.add_argument(
        "--unreviewed-only",
        action="store_true",
        help="exclude accepted and rejected examples",
    )
    args = parser.parse_args()
    if args.limit is not None and args.limit < 1:
        parser.error("--limit must be positive")
    splits, _ = load_reviewed_splits(args.data_dir, args.reviews)
    candidates = splits[args.split]
    if args.scorer_only:
        candidates = [row for row in candidates if row.get("origin") in SCORER_ORIGINS]
    if args.hosted_only:
        candidates = [row for row in candidates if row.get("origin") == "hosted_draft"]
    if args.unreviewed_only:
        candidates = [row for row in candidates if not row.get("review_decision")]
    selected = export(select(candidates, args.limit), args.split)
    data = (
        jsonl(selected)
        if args.format == "jsonl"
        else markdown(
            selected, args.split, args.rubric, args.rubric.read_text(encoding="utf-8")
        )
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    try:
        with args.output.open("xb") as stream:
            stream.write(data)
    except FileExistsError:
        parser.error("output exists; choose a new file")
    counts = Counter(tag for row in selected for tag in row["selection_tags"])
    print(
        json.dumps(
            {
                "split": args.split,
                "available": len(candidates),
                "selected": len(selected),
                "observed_selection_tags": dict(sorted(counts.items())),
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
