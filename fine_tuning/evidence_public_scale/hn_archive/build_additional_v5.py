"""Build an isolated, source-bound HN enrichment of YC v4, offline."""

import hashlib
import json
from pathlib import Path
from urllib.parse import urlsplit

from fine_tuning.dataset import canonical, jsonl, training_row, validate_splits
from fine_tuning.evidence_public_scale import archive_hn, collect
from services.shared.schemas import ScoreRequest
from services.workflow_providers import score_evidence, validate_evidence

ROOT = Path(__file__).resolve().parents[3]
SOURCE = ROOT / "fine_tuning/data/t06-public-yc-context-corrected-v4"
BASE = ROOT / "fine_tuning/data/t06-scorer-300-evidence"
DEST = ROOT / "fine_tuning/data/t06-public-hn-additional-v5"
LEDGER = Path(__file__).with_name("additional-v5.jsonl")
EXCLUDE = "c0cbdb1b1e36016d3c0fa140"
# Complete normalized comments: personal reports and requests, not verified outcomes.
PICKS = {
    "18180e34f1bc71420eb95585": "Potential buyer requests a case and raises a display terminology question.",
    "d899d768006f77dedb7b5074": "Visitor reports a trial button destination issue.",
    "cb008d04daa7ee2e15a73d04": "Creator describes the performance problem motivating the charting project.",
    "09d9e8210d0c19d079249119": "Commenter describes work building a similar editor for Vue.",
    "509fd6c1d0bc63c9e5b5cab3": "Commenter reports experience and dissatisfaction with competing monitoring products.",
    "693205c14c655a07aadd38ab": "Commenter reports a possible visa information discrepancy and asks about updates.",
    "012b7b071973f29ed26d2ca0": "Commenter describes a browser automation workflow used at Segment.",
    "548f9b9d3a6a2202bb6ed8b1": "Commenter requests OpenXR integration for existing software.",
    "1f52a08ff33f93d2c92d377d": "Commenter reports a missing scrolling behavior in the walkthrough.",
    "59608efc112dd04e7ce23d48": "Commenter describes seeking frontend-based report generation.",
    "38f439a3ee22e75753cc1605": "Commenter requests a word counter and describes a personal use.",
}


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    if DEST.exists() or LEDGER.exists():
        raise ValueError("destination or ledger already exists")
    archive_hn.verify()
    _, frozen, heldout = collect.split_data()
    manifest = json.loads((SOURCE / "manifest.json").read_text(encoding="utf8"))
    splits = {}
    for name in ("train", "validation", "test"):
        raw = (SOURCE / (name + ".jsonl")).read_bytes()
        if sha(raw) != manifest["split_sha256"][name] or (
            name != "train" and sha(raw) != frozen[name]
        ):
            raise ValueError("source or heldout hash mismatch: " + name)
        splits[name] = collect.rows(SOURCE / (name + ".jsonl"))
    original = {r["id"]: r for r in collect.rows(BASE / "train.jsonl")}
    train = {r["id"]: r for r in splits["train"]}
    observations = {
        o["id"]: o for group in archive_hn.targets()[0].values() for o in group
    }
    receipts = {
        r["request_url"]: r
        for r in collect.rows(archive_hn.RECEIPTS)
        if r.get("outcome") == "archived"
    }
    review = {
        r["observation_id"]: r
        for r in collect.rows(
            Path(__file__).with_name("relevance_review_context_corrected_v2.jsonl")
        )
    }
    ledger = []
    for key, reason in PICKS.items():
        obs = observations[key]
        row = train[obs["train_example_id"]]
        prior = json.loads(original[row["id"]]["messages"][1]["content"])
        payload = json.loads(row["messages"][1]["content"])
        if (
            payload["evidence"] != prior["evidence"]
            or prior["evidence"][0]["source"] != "hackernews"
        ):
            raise ValueError("not an unchanged HN example: " + key)
        if review[key]["disposition"] != "reviewed_not_selected":
            raise ValueError("already selected: " + key)
        receipt = receipts[obs["request_url"]]
        result = next(
            x for x in receipt["comment_results"] if x["observation_id"] == key
        )
        raw = (
            archive_hn.OUT / "bodies" / (receipt["raw_sha256"] + ".body")
        ).read_bytes()
        if (
            sha(raw) != receipt["raw_sha256"]
            or result["outcome"] != "matched_normalized_text_and_attribution"
        ):
            raise ValueError("archive mismatch: " + key)
        thread = json.loads(raw.decode("utf8"))
        comment_id = urlsplit(obs["url"]).query.removeprefix("id=")
        child = next(c for c in thread["children"] if str(c.get("id")) == comment_id)
        quote = obs["text"]
        if (
            quote != collect.clean(child.get("text"))
            or collect.canonical(obs["url"]) in heldout
            or collect.canonical(obs["source_url"]) in heldout
        ):
            raise ValueError("quote or heldout mismatch: " + key)
        payload["evidence"].append(
            {
                "card_id": row["id"],
                "evidence_id": "hn:" + key,
                "quote": quote,
                "source": "hackernews_comment",
                "platform": "hackernews",
                "url": obs["url"],
                "retrieved_at": receipt["retrieved_utc"],
            }
        )
        req = ScoreRequest.model_validate(payload)
        if len(validate_evidence(req.evidence)) != len(req.evidence):
            raise ValueError("invalid or duplicate evidence: " + key)
        old_hash = row["content_sha256"]
        replacement = training_row(
            row["id"],
            row["origin"],
            [
                dict(row["messages"][0]),
                {"role": "user", "content": canonical(payload)},
                {
                    "role": "assistant",
                    "content": canonical(score_evidence(req).model_dump(mode="json")),
                },
            ],
        )
        row.clear()
        row.update(replacement)
        ledger.append(
            {
                "observation_id": key,
                "train_example_id": row["id"],
                "reason": reason,
                "comment_url": obs["url"],
                "thread_url": obs["source_url"],
                "archive_request_url": receipt["request_url"],
                "archive_sha256": receipt["raw_sha256"],
                "retrieved_utc": receipt["retrieved_utc"],
                "author": obs["author"],
                "published": obs["published"],
                "quote": quote,
                "normalization": "HTML tags removed, entities decoded, whitespace collapsed; limited to 1200 characters",
                "source_content_sha256": old_hash,
                "new_content_sha256": row["content_sha256"],
                "scope": "Individual source statement; unverified and not population evidence.",
            }
        )
    if len({x["train_example_id"] for x in ledger}) != len(PICKS):
        raise ValueError("expected one selection per idea")
    excluded = train[EXCLUDE]
    assert "Verbling" in json.loads(excluded["messages"][1]["content"])["idea"]["text"]
    assert any(
        r["id"] == "48901fea698a58903129e127"
        and "Cambly" in r["messages"][1]["content"]
        for r in splits["test"]
    )
    splits["train"] = [r for r in splits["train"] if r["id"] != EXCLUDE]
    validate_splits(splits)
    encoded = {n: jsonl(v) for n, v in splits.items()}
    for n in ("validation", "test"):
        if encoded[n] != (SOURCE / (n + ".jsonl")).read_bytes():
            raise ValueError("heldout changed")
    ledger_bytes = jsonl(ledger)
    DEST.mkdir()
    for n, data in encoded.items():
        (DEST / (n + ".jsonl")).write_bytes(data)
    LEDGER.write_bytes(ledger_bytes)
    out = {
        "source_dataset": str(SOURCE.relative_to(ROOT)).replace("\\", "/"),
        "source_split_sha256": manifest["split_sha256"],
        "split_sha256": {n: sha(v) for n, v in encoded.items()},
        "selection_ledger_sha256": sha(ledger_bytes),
        "builder_sha256": sha(Path(__file__).read_bytes()),
        "selected_comments": len(ledger),
        "selected_ideas": len(PICKS),
        "excluded_train": [
            {
                "id": EXCLUDE,
                "content_sha256": excluded["content_sha256"],
                "reason": "Conservative semantic overlap: Verbling language learning through video chat and test Cambly English tutoring over video chat.",
                "heldout_id": "48901fea698a58903129e127",
            }
        ],
    }
    (DEST / "manifest.json").write_text(
        json.dumps(out, indent=2) + "\n", encoding="utf8"
    )
    print(json.dumps(out, indent=2))


if __name__ == "__main__":
    main()
