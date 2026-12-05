"""Verify and prepare an isolated, unlabelled OpenAPI evidence request offline."""

import hashlib
import html
import json
import re
from pathlib import Path

from fine_tuning.evidence_public_scale.collect import canonical, split_data
from services.shared.schemas import ScoreRequest

P = Path(__file__).resolve().parent
ROOT = P.parents[1]
ARCHIVE = P / "archive-independent-auth"
OUT = P / "openapi-auth-independent.request.json"


def main():
    receipt = json.loads((ARCHIVE / "receipts.json").read_text(encoding="utf-8"))[0]
    assert receipt["status"] == 200 and receipt["url"].endswith("/38612627")
    raw = (ARCHIVE / "bodies" / (receipt["sha256"] + ".body")).read_bytes()
    assert (
        hashlib.sha256(raw).hexdigest() == receipt["sha256"]
        and len(raw) == receipt["bytes"]
    )
    item = json.loads(raw)
    assert (
        item["id"] == 38612627
        and item["author"] == "NickFanion"
        and not item.get("deleted")
    )
    quote = html.unescape(item["text"])
    assert "The hard part will still be figuring out the auth headers/calls" in quote
    request = json.loads(
        (P / "openapi-auth-demand-v4.request.json").read_text(encoding="utf-8")
    )
    _, _, heldout = split_data()
    source = ROOT / "fine_tuning/data/t06-public-yc-context-corrected-v4"
    manifest = json.loads((source / "manifest.json").read_text(encoding="utf-8"))
    for split in ("train", "validation", "test"):
        raw_split = (source / (split + ".jsonl")).read_bytes()
        assert hashlib.sha256(raw_split).hexdigest() == manifest["split_sha256"][split]
        if split != "train":
            heldout.update(
                canonical(u)
                for u in re.findall(
                    r'https?://[^\s"\\<>]+',
                    raw_split.decode("utf-8").lower().replace("\\/", "/"),
                )
            )
    url = "https://news.ycombinator.com/item?id=38612627"
    assert canonical(url) not in heldout
    evidence_id = "hn-38612627-" + receipt["sha256"][:16]
    request["evidence"].append(
        {
            "evidence_id": evidence_id,
            "card_id": evidence_id,
            "source": "hackernews_comment",
            "platform": "hackernews",
            "url": url,
            "quote": quote,
            "retrieved_at": receipt["retrieved_utc"],
        }
    )
    ScoreRequest.model_validate(request)
    encoded = json.dumps(request, ensure_ascii=False, indent=2) + "\n"
    OUT.write_text(encoded, encoding="utf-8", newline="\n")
    print(
        json.dumps(
            {
                "source_sha256": receipt["sha256"],
                "request_sha256": hashlib.sha256(encoded.encode()).hexdigest(),
                "canonical_heldout_overlap": False,
                "dataset_modified": False,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
