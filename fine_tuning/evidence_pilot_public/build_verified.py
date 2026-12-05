"""Build and verify isolated pilot requests against archived public responses."""

import hashlib
import json
import shutil
from pathlib import Path

P = Path(__file__).resolve().parent
ROOT = P.parents[1]
ARCHIVE = P / "archive"
DATA = ROOT / "fine_tuning/data/t06-scorer-300-evidence"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def rows(path):
    return [
        json.loads(x)
        for x in path.read_text(encoding="utf-8-sig").splitlines()
        if x.strip()
    ]


def originals():
    return {
        r["id"]: json.loads(r["messages"][1]["content"])
        for r in rows(DATA / "train.jsonl")
    }


def inputs():
    receipts = json.loads((ARCHIVE / "receipts.json").read_text(encoding="utf-8"))
    # Previously collected byte-for-byte README, with its original receipt.
    prior = rows(
        ROOT / "fine_tuning/evidence_public_scale/readme_archive/attempts.jsonl"
    )
    a = next(x for x in prior if x["train_example_id"] == "0cae95b65afb6a41bcbc97da")
    return receipts, a


def source_body(receipt):
    raw = (ARCHIVE / "bodies" / (receipt["sha256"] + ".body")).read_bytes()
    if digest(raw) != receipt["sha256"] or len(raw) != receipt["bytes"]:
        raise ValueError("archived body mismatch")
    return raw.decode("utf-8")


def hn_item(body, item_id):
    root = json.loads(body)
    stack = [root]
    while stack:
        node = stack.pop()
        if node.get("id") == item_id:
            return node
        stack.extend(node.get("children", []))
    raise ValueError("Hacker News item missing from archived thread")


def build(write=False):
    from fine_tuning.evidence_public_scale.collect import canonical, split_data
    from services.shared.schemas import ScoreRequest
    from services.workflow_providers import validate_evidence

    data, hashes, heldout = split_data()
    receipts, prior = inputs()
    if write:
        source = (
            ROOT
            / "fine_tuning/evidence_public_scale/readme_archive/bodies"
            / (prior["raw_sha256"] + ".body")
        )
        shutil.copyfile(source, ARCHIVE / "bodies" / (prior["raw_sha256"] + ".body"))
    receipts.append(
        {
            "url": prior["request_url"],
            "status": prior["status_code"],
            "sha256": prior["raw_sha256"],
            "bytes": prior["raw_bytes"],
            "retrieved_utc": prior["retrieved_utc"],
            "headers": prior["response_headers"],
            "prior_receipt": "fine_tuning/evidence_public_scale/readme_archive/attempts.jsonl",
        }
    )
    by_url = {r["url"]: r for r in receipts}
    train = originals()
    # Each quote must occur in the archived response, including JSON string values.
    specs = {
        "heatmap": (
            "e6ab602318dcb5e7ecac69b1",
            [
                (
                    "original",
                    "https://github.com/pa7/heatmap.js",
                    "https://raw.githubusercontent.com/pa7/heatmap.js/master/docs/index.html",
                    "A DOM node where the heatmap canvas should be appended",
                    "Project documentation; describes an existing tool.",
                ),
                (
                    "config",
                    "https://github.com/pa7/heatmap.js/blob/master/docs/index.html",
                    "https://raw.githubusercontent.com/pa7/heatmap.js/master/docs/index.html",
                    "The blur factor that will be applied to all datapoints.",
                    "Project documentation; not user satisfaction or a benchmark.",
                ),
                (
                    "leaflet",
                    "https://github.com/Leaflet/Leaflet.heat",
                    "https://raw.githubusercontent.com/Leaflet/Leaflet.heat/gh-pages/README.md",
                    "additionally clustering points into a grid for performance.",
                    "Project performance claim; no independent benchmark.",
                ),
            ],
        ),
        "audiokit": (
            "0cae95b65afb6a41bcbc97da",
            [
                (
                    "original",
                    "https://github.com/AudioKit/AudioKit",
                    "https://raw.githubusercontent.com/AudioKit/AudioKit/HEAD/README.md",
                    "AudioKit is an audio synthesis, processing, and analysis platform for iOS, macOS (including Catalyst), and tvOS.",
                    "Project-authored description, not independent evaluation.",
                ),
                (
                    "migration",
                    "https://github.com/AudioKit/AudioKit/blob/main/Sources/AudioKit/AudioKit.docc/MigrationGuide.md",
                    "https://raw.githubusercontent.com/AudioKit/AudioKit/main/Sources/AudioKit/AudioKit.docc/MigrationGuide.md",
                    "AudioKit 5.3 is a Swift-only package",
                    "Version-specific project migration guide.",
                ),
                (
                    "engine",
                    "https://github.com/AudioKit/AudioKit/blob/main/Sources/AudioKit/Internals/Engine/AudioEngine.swift",
                    "https://raw.githubusercontent.com/AudioKit/AudioKit/main/Sources/AudioKit/Internals/Engine/AudioEngine.swift",
                    "AudioKit's wrapper for AVAudioEngine",
                    "Implementation description, not a privacy assessment.",
                ),
            ],
        ),
        "openapi": (
            "a93404eb4d8c1b2c265d22dd",
            [
                (
                    "original",
                    "https://news.ycombinator.com/item?id=38012032",
                    "https://hn.algolia.com/api/v1/items/38012032",
                    "OpenAPI DevTools",
                    "Original thread title; archival API replaces some punctuation with U+FFFD.",
                ),
                (
                    "auth",
                    "https://news.ycombinator.com/item?id=38012423",
                    "https://hn.algolia.com/api/v1/items/38012032",
                    "I wish this would document the auth headers.",
                    "One historical user comment, not representative demand.",
                ),
                (
                    "search",
                    "https://news.ycombinator.com/item?id=38050069",
                    "https://hn.algolia.com/api/v1/items/38012032",
                    "been spending 3 days looking for",
                    "One self-report; archive replaces some punctuation with U+FFFD.",
                ),
                (
                    "project",
                    "https://github.com/Spencerx/OpenAPI-DevTools",
                    "https://raw.githubusercontent.com/Spencerx/OpenAPI-DevTools/main/README.md",
                    "OpenAPI DevTools is a browser extension that generates OpenAPI specifications in real time from network requests.",
                    "Project-authored claim; repository is a copy of the linked project.",
                ),
                (
                    "alternative",
                    "https://github.com/agvmdsa/spec-catcher",
                    "https://raw.githubusercontent.com/agvmdsa/spec-catcher/main/README.md",
                    "SpecCatcher hooks into your browser's network traffic in real-time",
                    "Project-authored claim, not independently tested.",
                ),
            ],
        ),
    }
    manifest = []
    for name, (ident, entries) in specs.items():
        payload = dict(train[ident])
        old = payload["evidence"][0]
        payload["evidence"] = []
        for key, url, fetch, quote, limit in entries:
            receipt = by_url[fetch]
            body = source_body(receipt)
            if receipt.get("status") != 200 or quote not in body:
                raise ValueError("missing archived source quote: " + key)
            if "ycombinator.com/item?id=" in url:
                item_id = int(url.rsplit("=", 1)[1])
                node = hn_item(body, item_id)
                if node.get("deleted") or quote not in (
                    node.get("title") if key == "original" else node.get("text") or ""
                ):
                    raise ValueError("quote not in cited Hacker News item")
            if canonical(url) in heldout:
                raise ValueError("held-out source overlap: " + url)
            evidence_id = (
                old["evidence_id"]
                if key == "original"
                else "verified-" + name + "-" + key
            )
            payload["evidence"].append(
                {
                    "evidence_id": evidence_id,
                    "card_id": ident if key == "original" else evidence_id,
                    "source": old["source"]
                    if key == "original"
                    else ("hackernews" if "ycombinator" in url else "github"),
                    "platform": old["platform"]
                    if key == "original"
                    else ("hackernews" if "ycombinator" in url else "github"),
                    "url": url,
                    "quote": quote,
                    "retrieved_at": receipt["retrieved_utc"],
                }
            )
            manifest.append(
                {
                    "request": name,
                    "train_example_id": ident,
                    "evidence_id": evidence_id,
                    "url": url,
                    "quote": quote,
                    "limitation": limit,
                    "receipt": receipt,
                }
            )
        request = ScoreRequest.model_validate(payload)
        if len(validate_evidence(request.evidence)) != len(request.evidence):
            raise ValueError("duplicate source URL")
        out = (json.dumps(payload, ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        path = P / (name + ".request.json")
        if write:
            path.write_bytes(out)
        elif path.read_bytes() != out:
            raise ValueError("request differs from verified evidence: " + name)
    encoded = (
        "".join(
            json.dumps(x, ensure_ascii=False, sort_keys=True) + "\n" for x in manifest
        )
    ).encode("utf-8")
    if write:
        (P / "input_sources.jsonl").write_bytes(encoded)
    elif (P / "input_sources.jsonl").read_bytes() != encoded:
        raise ValueError("source manifest mismatch")
    return {
        "requests": len(specs),
        "evidence_items": len(manifest),
        "split_sha256": hashes,
        "canonical_heldout_overlap": False,
    }


if __name__ == "__main__":
    import sys

    print(json.dumps(build(write="--write" in sys.argv), indent=2))
