"""CLI for creating a reproducible, reviewable M10t JSONL dataset."""

import json
from argparse import ArgumentParser
from collections import Counter
from hashlib import sha256
from pathlib import Path

from fine_tuning.dataset import (
    BASELINE_HASHES,
    FT,
    KB,
    apply_reviews,
    build_cards,
    build_expanded_splits,
    jsonl,
)

if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--output-dir", type=Path, default=FT / "data")
    parser.add_argument("--reviews", type=Path, default=FT / "reviews/human.jsonl")
    parser.add_argument(
        "--public-evidence",
        action="store_true",
        help="integrate the documented, byte-verified public evidence selection",
    )
    parser.add_argument(
        "--public-evidence-v2",
        action="store_true",
        help="integrate the expanded, source-checked README selection",
    )
    parser.add_argument(
        "--public-evidence-hn",
        action="store_true",
        help="add selected verified HN comments to the public README draft",
    )
    parser.add_argument(
        "--public-evidence-hn-reviewed",
        action="store_true",
        help="add the expanded HN relevance selection",
    )
    args = parser.parse_args()
    if (
        sum(
            (
                args.public_evidence,
                args.public_evidence_v2,
                args.public_evidence_hn,
                args.public_evidence_hn_reviewed,
            )
        )
        > 1
    ):
        parser.error("choose only one public evidence selection")
    targets = [
        args.output_dir / f"{name}.jsonl" for name in ("train", "validation", "test")
    ]
    targets.append(args.output_dir / "manifest.json")
    if any(path.exists() for path in targets):
        parser.error("output exists; choose an empty directory")
    cards = build_cards()
    splits = build_expanded_splits(cards)
    apply_reviews(
        [row for group in splits.values() for row in group], args.reviews, "human"
    )
    evidence_manifest = None
    if args.public_evidence:
        from fine_tuning.evidence_public_scale.integrate import integrate

        evidence_manifest = integrate(splits)
    elif args.public_evidence_v2:
        from fine_tuning.evidence_public_scale.integrate_v2 import integrate

        evidence_manifest = integrate(splits)
    elif args.public_evidence_hn:
        from fine_tuning.evidence_public_scale.integrate_hn import integrate

        evidence_manifest = integrate(splits)
    elif args.public_evidence_hn_reviewed:
        from fine_tuning.evidence_public_scale.integrate_hn_review import integrate

        evidence_manifest = integrate(splits)
    for name in ("validation", "test"):
        if sha256(jsonl(splits[name])).hexdigest() != BASELINE_HASHES[name]:
            raise ValueError(f"reviews would alter preserved {name} content")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    manifest = {
        "seed": "sha256-card-id",
        "rubric_version": "rubric-v1",
        "cards_by_source": dict(Counter(card.source for card in cards)),
        "splits": {},
        "provenance": "data/kb/sources.json",
        "input_sha256": {
            str(path.relative_to(FT.parent)).replace("\\", "/"): sha256(
                path.read_bytes()
            ).hexdigest()
            for path in (KB / "snapshot.jsonl", KB / "sources.json", FT / "cases.tsv")
        },
        "baseline_split_sha256": BASELINE_HASHES,
        "reviews_sha256": sha256(args.reviews.read_bytes()).hexdigest()
        if args.reviews.exists()
        else None,
        "expansion": "retain evidence-present baseline training rows; fill 100 evidence-present scorer rows per source in sha256-card-id order",
    }
    if evidence_manifest is not None:
        manifest["public_evidence"] = evidence_manifest
    for name, rows in splits.items():
        data = jsonl(rows)
        with (args.output_dir / f"{name}.jsonl").open("xb") as stream:
            stream.write(data)
        manifest["splits"][name] = {
            "count": len(rows),
            "origins": dict(Counter(row["origin"] for row in rows)),
            "reviewed": sum(row["hand_checked"] for row in rows),
            "scorer_reviewed": sum(
                row["hand_checked"] and row["origin"] == "m9_rule_teacher"
                for row in rows
            ),
            "sha256": sha256(data).hexdigest(),
        }
    with (args.output_dir / "manifest.json").open("x", encoding="utf-8") as stream:
        stream.write(json.dumps(manifest, indent=2, sort_keys=True) + "\n")
    print(json.dumps(manifest["splits"], indent=2))
