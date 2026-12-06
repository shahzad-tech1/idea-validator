"""Build an isolated competition request from verified archived project READMEs."""

import hashlib
import json
import re
from pathlib import Path

from fine_tuning.evidence_public_scale.collect import canonical, split_data
from services.shared.schemas import ScoreRequest

P = Path(__file__).resolve().parent
ROOT = P.parents[1]
SOURCES = [
    (
        "archive-heatmap-review",
        0,
        "https://github.com/pa7/heatmap.js",
        "Dynamic Heatmaps for the Web.",
    ),
    (
        "archive-heatmap-simpleheat",
        0,
        "https://github.com/mourner/simpleheat",
        "A super-tiny JavaScript library for drawing heatmaps with Canvas.",
    ),
    (
        "archive-heatmap-review",
        2,
        "https://github.com/vasturiano/heatmap2d",
        "A web component to represent a set of 2-dimensional data points as a density heatmap in a canvas.",
    ),
    (
        "archive-heatmap-review",
        3,
        "https://github.com/lucasb-eyer/libheatmap",
        "- But only for the browser, and\n    - too slow when millions of points are involved.",
    ),
]


def main():
    _, _, heldout = split_data()
    source = ROOT / "fine_tuning/data/t06-public-yc-context-corrected-v4"
    manifest = json.loads((source / "manifest.json").read_text(encoding="utf-8"))
    for split in ("train", "validation", "test"):
        raw = (source / (split + ".jsonl")).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == manifest["split_sha256"][split]
        if split != "train":
            heldout.update(
                canonical(u)
                for u in re.findall(
                    r'https?://[^\s"\\<>]+',
                    raw.decode("utf-8").lower().replace("\\/", "/"),
                )
            )
    request = json.loads((P / "heatmap.request.json").read_text(encoding="utf-8"))
    added = []
    for directory, index, url, quote in SOURCES:
        archive = P / directory
        receipt = json.loads((archive / "receipts.json").read_text(encoding="utf-8"))[
            index
        ]
        assert receipt["status"] == 200
        raw = (archive / "bodies" / (receipt["sha256"] + ".body")).read_bytes()
        assert (
            len(raw) == receipt["bytes"]
            and hashlib.sha256(raw).hexdigest() == receipt["sha256"]
        )
        assert quote in raw.decode("utf-8") and canonical(url) not in heldout
        if url.endswith("/libheatmap"):
            body = raw.decode("utf-8")
            quote = body[
                body.index("While investigating data from") : body.index(
                    "- Your favourite dataviz library"
                )
            ].strip()
        key = "heatmap-review-" + receipt["sha256"][:16]
        added.append(
            {
                "evidence_id": key,
                "card_id": key,
                "source": "github",
                "platform": "github",
                "url": url,
                "quote": quote,
                "retrieved_at": receipt["retrieved_utc"],
            }
        )
    request["evidence"].extend(added)
    ScoreRequest.model_validate(request)
    encoded = json.dumps(request, ensure_ascii=False, indent=2) + "\n"
    (P / "heatmap-competition-reviewed.request.json").write_text(
        encoded, encoding="utf-8", newline="\n"
    )
    print(
        json.dumps(
            {
                "new_verified_sources": len(added),
                "request_sha256": hashlib.sha256(encoded.encode()).hexdigest(),
                "heldout_canonical_overlap": False,
                "datasets_modified": False,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
