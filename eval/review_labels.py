"""Offline review evaluation against frozen completed retrieval, with no adjudication.

Run with --help for the reproducible submission command's arguments.
Only the label ``relevant`` counts toward precision; context is nonrelevant.
"""

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

LABELS = ("relevant", "context", "irrelevant")
ENCODING_ID = "31e8e7912407fcb7003d8ed2#3bd3271daa6d4c55"
FROZEN_QUOTE = (
    "Simple password & identity management for teams. Acquired by LogMeIn\u2026"
)
EXPORTED_QUOTE = FROZEN_QUOTE[:-1] + "\u00e2\u20ac\u00a6"


def evaluate(frozen, reviews, *, allow_known_quote_encoding=False):
    """Validate complete reviews, then return deterministic metrics.

    Missing retrieval ranks count as nonrelevant. Missing review labels are errors.
    The optional exception is restricted to Shahzad's known passwords rank 2
    mojibake export; it never changes a label or the frozen artifact.
    """
    if not isinstance(frozen, list) or not frozen:
        raise ValueError("frozen artifact must contain queries")
    expected = {}
    cases = []
    for case in frozen:
        name = case["case"]
        if name in cases:
            raise ValueError(f"duplicate case: {name}")
        cases.append(name)
        for rank, hit in enumerate(case["completed"]["results"], 1):
            eid = hit["evidence_id"]
            if eid in expected:
                raise ValueError(f"duplicate evidence ID: {eid}")
            expected[eid] = (name, rank, hit)
    if len(reviews) != 2:
        raise ValueError("exactly two reviews required")
    reviewer_names = [r.get("reviewer") for r in reviews]
    if any(not isinstance(n, str) or not n for n in reviewer_names):
        raise ValueError("reviewer names required")
    if len(set(reviewer_names)) != 2:
        raise ValueError("reviewers must have distinct names")
    exceptions = []
    for review in reviews:
        name = review["reviewer"]
        rows = review.get("labels")
        if not isinstance(rows, dict):
            raise ValueError(f"{name}: labels must be an object")
        if set(rows) != set(expected):
            raise ValueError(
                f"{name}: incomplete review or mismatched evidence IDs; "
                f"missing={sorted(set(expected) - set(rows))}; "
                f"unexpected={sorted(set(rows) - set(expected))}"
            )
        for eid, (case, rank, hit) in expected.items():
            row = rows[eid]
            if row.get("label") not in LABELS:
                raise ValueError(f"{name}: invalid label for {eid}")
            if row.get("reviewer") != name:
                raise ValueError(f"{name}: reviewer mismatch for {eid}")
            if (
                row.get("case") != case
                or type(row.get("rank")) is not int
                or row["rank"] != rank
            ):
                raise ValueError(f"{name}: case/rank mismatch for {eid}")
            for field in ("source", "url"):
                if row.get(field) != hit.get(field):
                    raise ValueError(f"{name}: {field} mismatch for {eid}")
            if row.get("quote") != hit["quote"]:
                known = (
                    allow_known_quote_encoding
                    and name == "shahzad"
                    and eid == ENCODING_ID
                    and case == "passwords"
                    and rank == 2
                    and hit["quote"] == FROZEN_QUOTE
                    and row.get("quote") == EXPORTED_QUOTE
                )
                if not known:
                    raise ValueError(f"{name}: quote mismatch for {eid}")
                exceptions.append(
                    {
                        "reviewer": name,
                        "case": case,
                        "rank": rank,
                        "evidence_id": eid,
                        "frozen_quote": hit["quote"],
                        "exported_quote": row["quote"],
                        "reason": "Known UTF-8 ellipsis decoded as Windows-1252 in review export",
                    }
                )
    metrics = {}
    for review in reviews:
        per_query = []
        for case in frozen:
            hits = case["completed"]["results"]
            cutoffs = {}
            for k in (5, 10):
                returned = len(hits[:k])
                relevant = sum(
                    review["labels"][h["evidence_id"]]["label"] == "relevant"
                    for h in hits[:k]
                )
                cutoffs[str(k)] = {
                    "relevant": relevant,
                    "returned": returned,
                    "strict_denominator": k,
                    "strict_precision": relevant / k,
                    "conditional_available_returned_precision": relevant / returned
                    if returned
                    else None,
                }
            per_query.append(
                {"case": case["case"], "returned": len(hits), "cutoffs": cutoffs}
            )
        aggregate = {}
        for k in (5, 10):
            values = [q["cutoffs"][str(k)] for q in per_query]
            relevant = sum(v["relevant"] for v in values)
            returned = sum(v["returned"] for v in values)
            available = [
                v["conditional_available_returned_precision"]
                for v in values
                if v["returned"]
            ]
            aggregate[str(k)] = {
                "relevant": relevant,
                "strict_denominator": len(cases) * k,
                "strict_macro_precision": relevant / (len(cases) * k),
                "returned": returned,
                "conditional_micro_available_returned_precision": relevant / returned
                if returned
                else None,
                "conditional_macro_available_returned_precision": sum(available)
                / len(available)
                if available
                else None,
                "conditional_macro_query_count": len(available),
            }
        metrics[review["reviewer"]] = {
            "label_counts": dict(
                Counter(r["label"] for r in review["labels"].values())
            ),
            "per_query": per_query,
            "aggregate": aggregate,
        }
    matrix = {a: {b: 0 for b in LABELS} for a in LABELS}
    disagreements = []
    paired = []
    for eid, (case, rank, hit) in expected.items():
        labels = [r["labels"][eid]["label"] for r in reviews]
        matrix[labels[0]][labels[1]] += 1
        item = {
            "case": case,
            "rank": rank,
            "evidence_id": eid,
            "quote": hit["quote"],
            "labels": dict(zip(reviewer_names, labels)),
        }
        paired.append(item)
        if labels[0] != labels[1]:
            disagreements.append(
                {
                    **item,
                    "status": "unresolved",
                    "rationales": {
                        r["reviewer"]: r["labels"][eid].get("rationale")
                        for r in reviews
                    },
                }
            )
    n = len(expected)
    agreed = n - len(disagreements)
    observed = agreed / n if n else None
    marginals = [
        Counter(r["labels"][eid]["label"] for eid in expected) for r in reviews
    ]
    chance = (
        sum(marginals[0][label] * marginals[1][label] for label in LABELS) / n**2
        if n
        else None
    )
    kappa = (observed - chance) / (1 - chance) if n and chance != 1 else None
    return {
        "schema_version": 1,
        "retrieval_variant": "completed",
        "query_count": len(cases),
        "reviewed_items": n,
        "relevant_label": "relevant",
        "label_categories": list(LABELS),
        "zero_hit_cases": [c["case"] for c in frozen if not c["completed"]["results"]],
        "validation": {
            "complete_reviews": True,
            "quote_encoding_exceptions": exceptions,
        },
        "reviewers": metrics,
        "agreement": {
            "reviewer_order": reviewer_names,
            "agreed": agreed,
            "total": n,
            "raw_agreement": observed,
            "expected_chance_agreement": chance,
            "cohen_kappa": kappa,
            "confusion_matrix": matrix,
        },
        "paired_labels": paired,
        "disagreements": disagreements,
        "adjudicated": False,
        "provenance": {
            "ali": "Supplied Ali review export; blinding is not established.",
            "shahzad": "Shahzad confirmed after seeing an assistant-generated draft; not a blinded independent review.",
            "strict_independence_established": False,
            "export_metadata_caveat": "Shahzad export annotation_type says independent human review; this is superseded by the disclosed draft exposure.",
        },
    }


def methodology(result, command):
    """Render submission prose exclusively from computed results."""
    a = result["agreement"]
    lines = [
        "# Retrieval review methodology",
        "",
        "Evaluate only the `completed.results` arrays in the original frozen artifact. "
        "Ranks are one-based array positions. Original and conservative variants are not labeled here. "
        "No retrieval services are called; no reranking or adjudication occurs.",
        "",
        "Evidence IDs must match the complete returned set for each reviewer. Case, rank, reviewer, "
        "quote, source and URL are validated. Unknown IDs, omitted labels, duplicate JSON keys, "
        "invalid labels and changed evidence fail evaluation. The only opt-in quote exception is "
        "Shahzad's passwords rank 2 ellipsis mojibake; both exact strings are recorded in the JSON. "
        "The frozen evidence and submitted labels are never altered.",
        "",
        "Labels are nominal categories: relevant, context, irrelevant. Only relevant counts as a "
        "precision hit. Raw agreement compares all three categories. Cohen's kappa is "
        "(observed agreement - expected agreement) / (1 - expected agreement), with expected "
        "agreement from reviewer category marginals. Undefined ratios are JSON null.",
        "",
        "Strict P@k = relevant returned items in ranks 1..k / k. Unfilled retrieval ranks "
        "are nonrelevant, whereas missing annotations are errors. Macro strict P@k averages "
        "all six queries, including zero-hit queries; its denominator is 6*k. "
        "Conditional available-returned precision divides by min(k, returned count), and is "
        "not P@k. Its micro aggregate pools returned items; its macro aggregate averages only "
        "queries with returned items. Zero-hit conditional precision is undefined and excluded "
        "only from that conditional macro average. Exported HTML metrics are ignored.",
        "",
        "Shahzad confirmed after seeing an assistant-generated draft. This was not blinded "
        "independent review, despite the export's annotation_type wording. Ali's blinding is "
        "not established. Agreement is descriptive consistency on this small frozen sample, "
        "not evidence of strictly independent assessment or population retrieval quality.",
        "",
        f"Computed: {a['agreed']}/{a['total']} labels agree; raw agreement "
        f"{a['raw_agreement']:.6f}; expected chance agreement {a['expected_chance_agreement']:.6f}; "
        f"Cohen's kappa {a['cohen_kappa']:.6f}.",
        "",
        "| Reviewer | Strict P@5 (all queries) | Strict P@10 (all queries) | Conditional micro @5 | Conditional micro @10 | Conditional macro @5 | Conditional macro @10 |",
        "| --- | ---: | ---: | ---: | ---: | ---: | ---: |",
    ]
    for name, values in result["reviewers"].items():
        five, ten = values["aggregate"]["5"], values["aggregate"]["10"]
        numbers = [
            five["strict_macro_precision"],
            ten["strict_macro_precision"],
            five["conditional_micro_available_returned_precision"],
            ten["conditional_micro_available_returned_precision"],
            five["conditional_macro_available_returned_precision"],
            ten["conditional_macro_available_returned_precision"],
        ]
        lines.append(f"| {name} | " + " | ".join(f"{v:.6f}" for v in numbers) + " |")
    lines.extend(
        [
            "",
            "Zero-hit cases: " + ", ".join(result["zero_hit_cases"]) + ". "
            "Each contributes 0 to strict P@5 and P@10. Per-query numerators and denominators are in the JSON.",
            "",
        ]
    )
    for d in result["disagreements"]:
        lines.append(
            f"Unresolved: {d['case']} rank {d['rank']} (`{d['evidence_id']}`): "
            + "; ".join(f"{n} = {label}" for n, label in d["labels"].items())
            + f". Frozen quote: {d['quote']!r}. No consensus label is assigned."
        )
    lines.extend(
        [
            "",
            "Reproduce from the repository root (Python standard library only):",
            "",
            "```powershell",
            command,
            "```",
            "",
            "Input paths and SHA-256 digests in the JSON identify the exact source bytes. "
            "Outputs omit timestamps and are deterministic for identical inputs and arguments. "
            "The two review exports remain external inputs and must be available at the supplied paths.",
            "",
        ]
    )
    return "\n".join(lines)


def load_json(path):
    def unique_pairs(pairs):
        value = {}
        for key, item in pairs:
            if key in value:
                raise ValueError(f"duplicate JSON key: {key}")
            value[key] = item
        return value

    return json.loads(
        Path(path).read_text(encoding="utf-8-sig"), object_pairs_hook=unique_pairs
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--frozen", required=True)
    parser.add_argument("--ali", required=True)
    parser.add_argument("--shahzad", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--methodology", required=True)
    parser.add_argument("--allow-known-quote-encoding", action="store_true")
    args = parser.parse_args()
    result = evaluate(
        load_json(args.frozen),
        [load_json(args.ali), load_json(args.shahzad)],
        allow_known_quote_encoding=args.allow_known_quote_encoding,
    )
    result["inputs"] = {
        role: {
            "path": Path(path).as_posix(),
            "sha256": hashlib.sha256(Path(path).read_bytes()).hexdigest(),
        }
        for role, path in (
            ("frozen", args.frozen),
            ("ali", args.ali),
            ("shahzad", args.shahzad),
        )
    }
    command = (
        "python eval/review_labels.py "
        + " ".join(
            f'--{key} "{getattr(args, key)}"'
            for key in ("frozen", "ali", "shahzad", "output", "methodology")
        )
        + (" --allow-known-quote-encoding" if args.allow_known_quote_encoding else "")
    )
    result["reproduction_command"] = command
    Path(args.output).write_text(
        json.dumps(result, indent=2, ensure_ascii=True, allow_nan=False) + "\n",
        encoding="utf-8",
    )
    Path(args.methodology).write_text(methodology(result, command), encoding="utf-8")


if __name__ == "__main__":
    main()
