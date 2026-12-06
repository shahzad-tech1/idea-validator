"""Prepare and verify the v4 Bose pilot using previously archived HN bytes."""

import hashlib
import html
import json
import re
from pathlib import Path

from fine_tuning.evidence_pilot_public.build_verified import hn_item, rows
from fine_tuning.evidence_public_scale.collect import canonical, split_data
from fine_tuning.groq_dimension_labeler import prepare_enriched_source
from services.shared.schemas import ScoreRequest
from services.workflow_providers import validate_evidence

P = Path(__file__).resolve().parent
ROOT = P.parents[1]
SOURCE = ROOT / "fine_tuning/data/t06-public-yc-context-corrected-v4"
ARCHIVE = ROOT / "fine_tuning/evidence_public_scale/hn_archive"
REQUEST = P / "bose-demand-v4-content-bound.request.json"
OUTPUT = P / "source-bose-demand-v4-content-bound"
LEDGER = P / "bose-demand-v4-content-bound.ledger.json"
ID = "97f9d81e1e758a7a448b47d8"


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def clean(s):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", s))).strip()


def run():
    _, frozen, heldout = split_data()
    manifest = json.loads((SOURCE / "manifest.json").read_text(encoding="utf-8"))
    raw = {
        n: (SOURCE / (n + ".jsonl")).read_bytes()
        for n in ("train", "validation", "test")
    }
    hashes = {n: sha(b) for n, b in raw.items()}
    assert hashes == manifest["split_sha256"]
    assert all(hashes[n] == frozen[n] for n in ("validation", "test"))
    approval = json.loads(
        (ROOT / "fine_tuning/rubric-approval.json").read_text(encoding="utf-8")
    )
    assert approval["decision"] == "approved"
    assert (
        sha((ROOT / "rubrics/rubric-v1-proposed.md").read_bytes())
        == approval["rubric_sha256"]
    )
    receipt = next(
        r
        for r in rows(ARCHIVE / "attempts.jsonl")
        if r.get("train_example_id") == ID and r.get("outcome") == "archived"
    )
    body = (ARCHIVE / "bodies" / (receipt["raw_sha256"] + ".body")).read_bytes()
    assert (
        receipt["status_code"] == 200
        and len(body) == receipt["raw_bytes"]
        and sha(body) == receipt["raw_sha256"]
    )
    tree = json.loads(body)
    assert (
        tree["id"] == 27034904
        and tree["title"]
        == "Show HN: Control your Bose headphones from your Mac's menubar"
    )
    comment = hn_item(body.decode("utf-8"), 27034961)
    assert comment["author"] == "dannyaziz97" and not comment.get("deleted")
    comment_text = clean(comment["text"])
    corroboration = hn_item(body.decode("utf-8"), 27037658)
    assert corroboration["author"] == "ronyfadel" and not corroboration.get("deleted")
    quote = "It's neat that it shows the Bose devices' battery level."
    assert quote in clean(corroboration["text"])
    records = [json.loads(line) for line in raw["train"].splitlines() if line.strip()]
    original = json.loads(
        next(r for r in records if r["id"] == ID)["messages"][1]["content"]
    )
    request = json.loads(json.dumps(original))
    assert request["evidence"][1]["quote"] in comment_text
    request["evidence"][0]["quote"] = tree["title"]
    request["evidence"][0]["retrieved_at"] = receipt["retrieved_utc"]
    request["evidence"][1]["quote"] = comment_text
    request["evidence"].append(
        {
            "evidence_id": "verified-bose-battery-display",
            "card_id": "verified-bose-battery-display",
            "source": "hackernews_comment",
            "platform": "hackernews",
            "url": "https://news.ycombinator.com/item?id=27037658",
            "quote": quote,
            "retrieved_at": receipt["retrieved_utc"],
        }
    )
    mappings = []
    for i, item in enumerate(request["evidence"]):
        previous = (
            original["evidence"][i]["evidence_id"]
            if i < len(original["evidence"])
            else None
        )
        binding = {
            "url": item["url"],
            "quote": item["quote"],
            "archive_sha256": receipt["raw_sha256"],
        }
        new_id = "hn-archive-" + sha(
            json.dumps(
                binding, ensure_ascii=False, sort_keys=True, separators=(",", ":")
            ).encode("utf-8")
        )
        item["evidence_id"] = new_id
        mappings.append(
            {"prior_evidence_id": previous, "evidence_id": new_id, **binding}
        )
    assert all(canonical(e["url"]) not in heldout for e in request["evidence"])
    parsed = ScoreRequest.model_validate(request)
    assert len(validate_evidence(parsed.evidence)) == len(request["evidence"])
    assert (
        request["idea"] == original["idea"] and request["rubric"] == original["rubric"]
    )
    encoded = json.dumps(request, ensure_ascii=False, indent=2) + "\n"
    if REQUEST.exists():
        assert REQUEST.read_text(encoding="utf-8") == encoded
    else:
        REQUEST.write_text(encoded, encoding="utf-8", newline="\n")
    ledger = (
        json.dumps(
            {
                "parent_dataset": "fine_tuning/data/t06-public-yc-context-corrected-v4",
                "example_id": ID,
                "receipt": receipt,
                "items": mappings,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n"
    )
    if LEDGER.exists():
        assert LEDGER.read_text(encoding="utf-8") == ledger
    else:
        LEDGER.write_text(ledger, encoding="utf-8", newline="\n")
    if not OUTPUT.exists():
        prepare_enriched_source(
            source_dir=SOURCE,
            example_id=ID,
            request_path=REQUEST,
            output_dir=OUTPUT,
            allow_evidence_corrections=True,
        )
    out_manifest = json.loads((OUTPUT / "manifest.json").read_text(encoding="utf-8"))
    assert out_manifest["source_split_sha256"] == hashes and out_manifest[
        "request_sha256"
    ] == sha(encoded.encode())
    for n in raw:
        out = (OUTPUT / (n + ".jsonl")).read_bytes()
        assert sha(out) == out_manifest["split_sha256"][n]
        if n != "train":
            assert out == raw[n]
    old = {r["id"]: r for r in records}
    new = {r["id"]: r for r in rows(OUTPUT / "train.jsonl")}
    assert old.keys() == new.keys()
    assert all(old[k] == new[k] for k in old if k != ID)
    assert new[ID]["messages"][1]["content"] == encoded and not new[ID]["hand_checked"]
    print(
        json.dumps(
            {
                "id": ID,
                "parent_split_sha256": hashes,
                "output_split_sha256": out_manifest["split_sha256"],
                "archive_sha256": receipt["raw_sha256"],
                "request_sha256": out_manifest["request_sha256"],
                "heldouts_byte_identical": True,
                "other_train_rows_identical": True,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    run()
