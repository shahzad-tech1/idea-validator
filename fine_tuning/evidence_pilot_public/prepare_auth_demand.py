"""Reconstruct and verify one offline evidence-enriched pilot dataset."""

import hashlib
import html
import json
from pathlib import Path

from fine_tuning.evidence_pilot_public import build_verified as pilot
from fine_tuning.evidence_public_scale.collect import canonical, split_data
from fine_tuning.groq_dimension_labeler import prepare_enriched_source
from services.shared.schemas import ScoreRequest

P = Path(__file__).resolve().parent
ROOT = P.parents[1]
SOURCE = ROOT / "fine_tuning/data/t06-public-yc-context-corrected-v4"
OUTPUT = P / "source-openapi-auth-demand-v4"
REQUEST = P / "openapi-auth-demand-v4.request.json"
ID = "a93404eb4d8c1b2c265d22dd"


def run():
    pilot.build()
    _, _, heldout = split_data()
    parent_manifest = json.loads((SOURCE / "manifest.json").read_text(encoding="utf-8"))
    data = {
        name: pilot.rows(SOURCE / (name + ".jsonl"))
        for name in ("train", "validation", "test")
    }
    hashes = {
        name: hashlib.sha256((SOURCE / (name + ".jsonl")).read_bytes()).hexdigest()
        for name in data
    }
    assert hashes == parent_manifest["split_sha256"]
    approval = json.loads(
        (ROOT / "fine_tuning/rubric-approval.json").read_text(encoding="utf-8")
    )
    rubric_hash = hashlib.sha256(
        (ROOT / "rubrics/rubric-v1-proposed.md").read_bytes()
    ).hexdigest()
    assert (
        approval["decision"] == "approved" and approval["rubric_sha256"] == rubric_hash
    )
    verified_pilot = json.loads(
        (P / "openapi.request.json").read_text(encoding="utf-8")
    )
    original = json.loads(
        next(r for r in data["train"] if r["id"] == ID)["messages"][1]["content"]
    )
    request = dict(original)
    # Correct the original constructed title, retaining v4's additional comment.
    request["evidence"] = [
        verified_pilot["evidence"][0],
        *original["evidence"][1:],
        *verified_pilot["evidence"][1:],
    ]
    receipts, _ = pilot.inputs()
    receipt = next(
        r
        for r in receipts
        if r["url"] == "https://hn.algolia.com/api/v1/items/38012032"
    )
    body = pilot.source_body(receipt)
    item = pilot.hn_item(body, 38013617)
    quote = (
        "I'll second/third the feature request for auto-including auth headers/calls "
        "(as many of the sites I'm trying to understand/use APIs from use persistent keys, "
        "and scraping these separately is just unnecessary extra time)."
    )
    assert (
        receipt["status"] == 200
        and not item.get("deleted")
        and quote in html.unescape(item["text"])
    )
    assert (
        item["author"] == "ricberw"
        and pilot.hn_item(body, 38012423)["author"] == "the_absurdist"
    )
    retained = original["evidence"][1]
    assert retained["url"].endswith("38012167") and retained["quote"] in html.unescape(
        pilot.hn_item(body, 38012167)["text"]
    )
    url = "https://news.ycombinator.com/item?id=38013617"
    assert canonical(url) not in heldout
    request["evidence"].append(
        {
            "evidence_id": "verified-openapi-auth-workaround",
            "card_id": "verified-openapi-auth-workaround",
            "source": "hackernews",
            "platform": "hackernews",
            "url": url,
            "quote": quote,
            "retrieved_at": receipt["retrieved_utc"],
        }
    )
    ScoreRequest.model_validate(request)
    assert (
        request["idea"] == original["idea"] and request["rubric"] == original["rubric"]
    )
    encoded = json.dumps(request, ensure_ascii=False, indent=2) + "\n"
    if REQUEST.exists():
        assert REQUEST.read_text(encoding="utf-8") == encoded
    else:
        REQUEST.write_text(encoded, encoding="utf-8", newline="\n")
    if not OUTPUT.exists():
        prepare_enriched_source(
            source_dir=SOURCE,
            example_id=ID,
            request_path=REQUEST,
            output_dir=OUTPUT,
            allow_evidence_corrections=True,
        )
    manifest = json.loads((OUTPUT / "manifest.json").read_text(encoding="utf-8"))
    assert manifest["source_split_sha256"] == hashes
    assert manifest["request_sha256"] == hashlib.sha256(encoded.encode()).hexdigest()
    for name in ("train", "validation", "test"):
        raw = (OUTPUT / (name + ".jsonl")).read_bytes()
        assert hashlib.sha256(raw).hexdigest() == manifest["split_sha256"][name]
        if name != "train":
            assert raw == (SOURCE / (name + ".jsonl")).read_bytes()
    actual = pilot.rows(OUTPUT / "train.jsonl")
    old = {r["id"]: r for r in data["train"]}
    assert {r["id"] for r in actual} == set(old)
    for row in actual:
        if row["id"] == ID:
            assert row["messages"][1]["content"] == encoded and not row["hand_checked"]
        else:
            assert row == old[row["id"]]
    print(
        json.dumps(
            {
                "example_id": ID,
                "rubric_sha256": rubric_hash,
                "archive_sha256": receipt["sha256"],
                "request_sha256": manifest["request_sha256"],
                "split_sha256": manifest["split_sha256"],
                "heldout_byte_identical": True,
                "other_train_rows_identical": True,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    run()
