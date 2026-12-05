"""Conservative public evidence triage and integration into a new draft.

The selection is a small, explicitly inspected subset; other candidates are
triaged for later review, not represented as individually adjudicated facts.
"""

import json
from collections import Counter
from hashlib import sha256
from pathlib import Path

from fine_tuning.dataset import canonical, training_row, validate_splits
from fine_tuning.evidence_public_scale import archive_readmes, collect
from services.shared.schemas import ScoreRequest
from services.workflow_providers import score_evidence

HERE = Path(__file__).resolve().parent
SELECTED = {
    "e6ab602318dcb5e7ecac69b1": (
        "# heatmap.js\nDynamic Heatmaps for the Web.",
        "The README describes the named heatmap project and matches the brief's heatmap use case.",
    ),
    "c5e893d8f469ebd7e3bad8af": (
        "A [Claude Code](https://claude.ai) skill that explains anything to anyone",
        "The README describes the named ELI5 explanation tool in the brief.",
    ),
    "7c324e0b011540629f85a1af": (
        "Keeper.sh is a simple & open-source calendar syncing tool.",
        "The README describes the named calendar synchronization tool in the brief.",
    ),
    "9025e170955faa80155e238b": (
        "Represent any GraphQL API as an interactive graph.",
        "The README describes the named GraphQL visualization tool in the brief.",
    ),
}


def assessments():
    observations = collect.rows(HERE / "evidence.jsonl") + collect.rows(
        HERE / "readme_evidence.jsonl"
    )
    candidates = {
        x["train_example_id"]: x for x in collect.rows(archive_readmes.INPUTS)
    }
    result = []
    for item in observations:
        key, kind = item["train_example_id"], item["kind"]
        entry = {
            "observation_id": item["id"],
            "train_example_id": key,
            "kind": kind,
            "source_url": item["url"],
            "source_body_sha256": item["m5_body_sha256"],
        }
        if kind == "readme_excerpt" and key in SELECTED:
            quote, reason = SELECTED[key]
            candidate = candidates[key]
            raw = (
                archive_readmes.OUT / "bodies" / (candidate["archive_sha256"] + ".body")
            ).read_bytes()
            if quote not in item["text"] or quote.encode("utf-8") not in raw:
                raise ValueError(
                    "selected excerpt is not in both observation and archive"
                )
            entry.update(
                disposition="integrate",
                relevance=reason,
                quote=quote,
                archive_sha256=candidate["archive_sha256"],
                scope="Project-authored description of an existing alternative; not proof of demand or quality.",
            )
        elif kind == "readme_excerpt":
            entry.update(
                disposition="needs_semantic_review",
                relevance="Byte-matched archive exists, but relevance and suitable excerpt have not been individually established.",
            )
        elif kind == "forum_comment":
            entry.update(
                disposition="needs_provenance_and_semantic_review",
                relevance="Thread association alone does not establish relevance; original response body was not retained.",
            )
        else:
            entry.update(
                disposition="needs_provenance_and_semantic_review",
                relevance="Structured metadata is not a verified quotation; original response body was not retained.",
            )
        result.append(entry)
    if len(result) != 453 or len({x["observation_id"] for x in result}) != 453:
        raise ValueError("unexpected observations or duplicate identity")
    if {
        x["train_example_id"] for x in result if x["disposition"] == "integrate"
    } != set(SELECTED):
        raise ValueError("missing selected evidence")
    return result


def integrate(splits):
    # These checks bind every observation to receipts, archived bytes, and frozen splits.
    archive_readmes.verify()
    assessment = assessments()
    candidates = {
        x["train_example_id"]: x for x in collect.rows(archive_readmes.INPUTS)
    }
    train = {row["id"]: row for row in splits["train"]}
    for item in assessment:
        if item["disposition"] != "integrate":
            continue
        key = item["train_example_id"]
        row, candidate = train[key], candidates[key]
        if (
            row["origin"] != "m9_rule_teacher"
            or row.get("hand_checked")
            or row["content_sha256"] != candidate["original_content_sha256"]
        ):
            raise ValueError("selected row changed or has a review")
        payload = json.loads(row["messages"][1]["content"])
        evidence = dict(candidate["input"]["evidence"][-1])
        evidence["quote"] = item["quote"]
        payload["evidence"].append(evidence)
        request = ScoreRequest.model_validate(payload)
        answer = score_evidence(request)
        messages = [
            dict(row["messages"][0]),
            {"role": "user", "content": canonical(payload)},
            {"role": "assistant", "content": canonical(answer.model_dump(mode="json"))},
        ]
        updated = training_row(key, row["origin"], messages)
        row.clear()
        row.update(updated)
    validate_splits(splits)
    encoded = "".join(canonical(x) + "\n" for x in assessment).encode()
    return {
        "method": "explicit source-specific selection; rule scorer regenerated; no human review implied",
        "selected": len(SELECTED),
        "observations": len(assessment),
        "dispositions": dict(Counter(x["disposition"] for x in assessment)),
        "assessment_sha256": sha256(encoded).hexdigest(),
        "archive_manifest_sha256": sha256(
            archive_readmes.MANIFEST.read_bytes()
        ).hexdigest(),
        "selection_code_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
    }


if __name__ == "__main__":
    archive_readmes.verify()
    report = assessments()
    path = HERE / "assessment.jsonl"
    with path.open("x", encoding="utf-8", newline="\n") as out:
        out.writelines(canonical(x) + "\n" for x in report)
    print(json.dumps(dict(Counter(x["disposition"] for x in report)), indent=2))
