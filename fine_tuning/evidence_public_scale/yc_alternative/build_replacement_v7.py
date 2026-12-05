"""Replace an overlapping training row and correct the HN ledger, offline."""

import hashlib
import json
from pathlib import Path

from fine_tuning.dataset import (
    build_cards,
    canonical,
    idea_text,
    jsonl,
    leakage_keys,
    metadata_urls,
    near_duplicate,
    scorer_example,
    training_row,
    validate_splits,
)
from fine_tuning.evidence_public_scale import collect
from services.shared.schemas import ScoreRequest
from services.workflow_providers import score_evidence, validate_evidence

ROOT = Path(__file__).resolve().parents[3]
SOURCE = ROOT / "fine_tuning/data/t06-public-hn-replacement-v6"
DEST = ROOT / "fine_tuning/data/t06-public-hn-replacement-v7"
ARCHIVE = Path(__file__).parent
CARD_ID = "dc57cdba349b7f925e01b602"
RECORD_ID = 100
COMPANY_URL = "https://www.ycombinator.com/companies/marketbrief"
DESCRIPTION = "Generate stories from SEC filings."
EXCLUDE = "422c34c6976e612d57b55a9f"
HELDOUT = "33f3efe4fc4319a1cf6c443f"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    if DEST.exists():
        raise ValueError("destination exists")
    old_manifest = json.loads((SOURCE / "manifest.json").read_text(encoding="utf8"))
    base_manifest = json.loads(
        (ROOT / "fine_tuning/data/t06-scorer-300-evidence/manifest.json").read_text(
            encoding="utf8"
        )
    )
    for path in ("data/kb/snapshot.jsonl", "data/kb/sources.json"):
        if sha((ROOT / path).read_bytes()) != base_manifest["input_sha256"][path]:
            raise ValueError("snapshot mismatch")
    splits = {}
    for name in ("train", "validation", "test"):
        raw = (SOURCE / (name + ".jsonl")).read_bytes()
        if sha(raw) != old_manifest["split_sha256"][name]:
            raise ValueError("source hash mismatch")
        splits[name] = collect.rows(SOURCE / (name + ".jsonl"))
    all_rows = [r for rows in splits.values() for r in rows]
    card = next(c for c in build_cards() if c.id == CARD_ID)
    if (card.name, card.url, card.summary) != ("MarketBrief", COMPANY_URL, DESCRIPTION):
        raise ValueError("card identity mismatch")
    if any(r["id"] == CARD_ID for r in all_rows):
        raise ValueError("card already used")
    receipt = json.loads((ARCHIVE / "receipts.json").read_text(encoding="utf8"))[-1]
    raw = (ARCHIVE / "bodies" / (receipt["sha256"] + ".body")).read_bytes()
    if (
        receipt["status"] != 200
        or sha(raw) != receipt["sha256"]
        or len(raw) != receipt["bytes"]
    ):
        raise ValueError("archive mismatch")
    record = next(c for c in json.loads(raw) if c["id"] == RECORD_ID)
    if (record["name"], record["url"], record["one_liner"]) != (
        "MarketBrief",
        COMPANY_URL,
        DESCRIPTION,
    ):
        raise ValueError("record mismatch")
    _, _, heldout_urls = collect.split_data()
    if (
        collect.canonical(COMPANY_URL) in heldout_urls
        or collect.canonical(receipt["url"]) in heldout_urls
    ):
        raise ValueError("source overlaps heldout")
    row = scorer_example(card, 0)
    payload = json.loads(row["messages"][1]["content"])
    binding = {
        "archive_sha256": receipt["sha256"],
        "company_id": RECORD_ID,
        "field": "one_liner",
        "quote": DESCRIPTION,
    }
    payload["evidence"] = [
        {
            "card_id": CARD_ID,
            "evidence_id": "yc-directory-" + sha(canonical(binding).encode()),
            "quote": DESCRIPTION,
            "source": "yc_oss_directory",
            "platform": "yc",
            "url": receipt["url"],
            "retrieved_at": receipt["retrieved_utc"],
        }
    ]
    req = ScoreRequest.model_validate(payload)
    if len(validate_evidence(req.evidence)) != 1:
        raise ValueError("invalid evidence")
    row = training_row(
        CARD_ID,
        "m9_rule_teacher",
        [
            row["messages"][0],
            {"role": "user", "content": canonical(payload)},
            {
                "role": "assistant",
                "content": canonical(score_evidence(req).model_dump(mode="json")),
            },
        ],
    )
    urls = metadata_urls()
    keys = leakage_keys(row, urls)
    # The archived directory aggregates many companies: compare company identities
    # across training, and all keys across heldouts, without banning its shared URL in train.
    for other in all_rows:
        if other["id"] == CARD_ID or urls.get(other["id"]) == COMPANY_URL:
            raise ValueError("company already used")
        if near_duplicate(idea_text(row), idea_text(other)):
            raise ValueError("lexical near duplicate")
    for other in splits["validation"] + splits["test"]:
        if keys & leakage_keys(other, urls):
            raise ValueError("heldout source collision")
    removed = next(r for r in splits["train"] if r["id"] == EXCLUDE)
    held = next(r for r in splits["validation"] if r["id"] == HELDOUT)
    if "react day picker" not in idea_text(
        removed
    ) or "react modern calendar datepicker" not in idea_text(held):
        raise ValueError("overlap identity mismatch")
    splits["train"] = [r for r in splits["train"] if r["id"] != EXCLUDE]
    splits["train"].append(row)
    if sum(r["origin"] == "m9_rule_teacher" for r in splits["train"]) != 300:
        raise ValueError("wrong scorer count")
    validate_splits(splits)
    encoded = {n: jsonl(rows) for n, rows in splits.items()}
    for n in ("validation", "test"):
        if encoded[n] != (SOURCE / (n + ".jsonl")).read_bytes():
            raise ValueError("heldout changed")
    ledger_path = (
        ROOT / "fine_tuning/evidence_public_scale/hn_archive/additional-v5.jsonl"
    )
    ledger_raw = ledger_path.read_bytes()
    if sha(ledger_raw) != old_manifest["prior_enrichment_ledger_sha256"]:
        raise ValueError("ledger hash mismatch")
    ledger = collect.rows(ledger_path)
    target = [x for x in ledger if x["observation_id"] == "38f439a3ee22e75753cc1605"]
    if (
        len(target) != 1
        or target[0]["reason"]
        != "Commenter requests a word counter and describes a personal use."
    ):
        raise ValueError("unexpected ledger entry")
    target[0]["reason"] = (
        "Commenter suggests a word counter and describes saying um when nervous; no app use is claimed."
    )
    corrected_ledger = jsonl(ledger)
    result = {
        "source_dataset": str(SOURCE.relative_to(ROOT)).replace("\\", "/"),
        "source_split_sha256": old_manifest["split_sha256"],
        "split_sha256": {n: sha(data) for n, data in encoded.items()},
        "replacement": {
            "card_id": CARD_ID,
            "company_name": card.name,
            "company_url": COMPANY_URL,
            "snapshot_sha256": base_manifest["input_sha256"]["data/kb/snapshot.jsonl"],
            "snapshot_sources_sha256": base_manifest["input_sha256"][
                "data/kb/sources.json"
            ],
            "archive_url": receipt["url"],
            "archive_sha256": receipt["sha256"],
            "archive_retrieved_utc": receipt["retrieved_utc"],
            "archive_record_id": RECORD_ID,
            "archive_field": "one_liner",
            "quote": DESCRIPTION,
            "evidence_id": payload["evidence"][0]["evidence_id"],
            "content_sha256": row["content_sha256"],
            "semantic_review": "Stories generated from SEC filings; no same company or comparable filing-to-story product identified in existing idea texts. Broad financial topic overlap remains.",
            "scope": "Archived directory description, not independent confirmation or evidence of demand.",
        },
        "train_scorer_count": 300,
        "heldout_unchanged": True,
        "builder_sha256": sha(Path(__file__).read_bytes()),
        "excluded_train": {
            "id": EXCLUDE,
            "content_sha256": removed["content_sha256"],
            "heldout_id": HELDOUT,
            "reason": "Both ideas describe customizable React date-picker components.",
        },
        "prior_exclusion": old_manifest["prior_exclusion"],
        "original_enrichment_ledger_sha256": sha(ledger_raw),
        "corrected_enrichment_ledger_sha256": sha(corrected_ledger),
        "ledger_correction": "One meeting-app reason clarified; quotes and evidence unchanged.",
    }
    DEST.mkdir()
    for n, data in encoded.items():
        (DEST / (n + ".jsonl")).write_bytes(data)
    (DEST / "enrichment-ledger.jsonl").write_bytes(corrected_ledger)
    (DEST / "manifest.json").write_text(
        json.dumps(result, indent=2) + "\n", encoding="utf8"
    )
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
