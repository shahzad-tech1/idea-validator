"""Correct reviewed v3 context defects using only the archived directory."""

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from fine_tuning.dataset import canonical, jsonl, training_row, validate_splits
from fine_tuning.evidence_public_scale.collect import canonical as url_key
from fine_tuning.evidence_public_scale.collect import rows, split_data
from fine_tuning.evidence_public_scale.yc_alternative.build import HERE, sha
from services.shared.schemas import ScoreRequest
from services.workflow_providers import score_evidence, validate_evidence

SOURCE = ROOT / "fine_tuning/data/t06-public-yc-context-corrected-v3"
PREVIOUS = ROOT / "fine_tuning/data/t06-public-yc-context-corrected-v2"
DEST = ROOT / "fine_tuning/data/t06-public-yc-context-corrected-v4"
LEDGER = HERE / "context-assessment-v4.jsonl"
PICKS = {
    "cda53ea43e7880b9cc0caf06": (
        "long_description",
        'Instead of each spouse "lawyering up,"\u200b Wevorce brings them together to work with a specially-trained attorney-mediator who guides the couple through a defined, but fully customized, settlement process.',
    ),
    "a00acdcb45e0bec81995fd3b": (
        "long_description",
        "Through one refreshingly easy, integrated platform, we automate and simplify your payroll, benefits, and HR, all while providing expert support.",
    ),
    "e53d2db8d55acae4e3ac6989": (
        "long_description",
        'LiftIgniter uses cutting edge data science to help publishers and retailers optimize their websites and mobile apps in real-time. Machine learning personalization puts the perfect piece of "content"\u200b (video, article, item to buy) in front the user at the exact moment when they are most likely to engage or convert - no tags or manual work required.',
    ),
    "7191aa79d7848b969d8a4297": (
        "long_description",
        "LeadGenius is the most efficient way to equip sales and marketing teams with custom B2B lead data at scale.",
    ),
}
EXCLUDED = {
    "f89f35a0e397ead8a89c8e3b": "The relevant source paragraph begins with the malformed name “hute”; a separate company-name mention does not directly describe the product. Restored the uncorrected v2 row."
}


def build():
    _, frozen, heldout = split_data()
    prior_manifest = json.loads((SOURCE / "manifest.json").read_text(encoding="utf-8"))
    older_manifest = json.loads(
        (PREVIOUS / "manifest.json").read_text(encoding="utf-8")
    )
    hashes = {
        n: sha((SOURCE / (n + ".jsonl")).read_bytes())
        for n in ("train", "validation", "test")
    }
    older_hashes = {n: sha((PREVIOUS / (n + ".jsonl")).read_bytes()) for n in hashes}
    if (
        hashes != prior_manifest["split_sha256"]
        or older_hashes != older_manifest["split_sha256"]
        or prior_manifest["source_split_sha256"] != older_hashes
    ):
        raise ValueError("source dataset hash mismatch")
    if any(
        hashes[n] != frozen[n] or older_hashes[n] != frozen[n]
        for n in ("validation", "test")
    ):
        raise ValueError("heldout mismatch")
    receipt = json.loads((HERE / "receipts.json").read_text(encoding="utf-8"))[-1]
    raw = (HERE / "bodies" / (receipt["sha256"] + ".body")).read_bytes()
    if (
        receipt["status"] != 200
        or len(raw) != receipt["bytes"]
        or sha(raw) != receipt["sha256"]
        or receipt["sha256"] != prior_manifest["archive_sha256"]
    ):
        raise ValueError("archive mismatch")
    if url_key(receipt["url"]) in heldout:
        raise ValueError("heldout source")
    companies = {c["id"]: c for c in json.loads(raw)}
    previous_ledger = rows(HERE / "assessment-v3.jsonl")
    if (
        sha((HERE / "assessment-v3.jsonl").read_bytes())
        != prior_manifest["assessment_sha256"]
    ):
        raise ValueError("prior ledger mismatch")
    index = {x["train_example_id"]: x for x in previous_ledger}
    splits = {n: rows(SOURCE / (n + ".jsonl")) for n in hashes}
    older = {r["id"]: r for r in rows(PREVIOUS / "train.jsonl")}
    decisions = []
    for row in splits["train"]:
        key = row["id"]
        if key not in PICKS and key not in EXCLUDED:
            continue
        prior = index[key]
        company = companies[prior["directory_record_id"]]
        if (
            prior["disposition"] != "selected"
            or company["url"] != prior["company_url"]
            or url_key(company["url"]) in heldout
        ):
            raise ValueError("invalid prior record")
        old_payload = json.loads(row["messages"][1]["content"])
        old = old_payload["evidence"][0]
        if (
            old["evidence_id"] != prior["corrected_evidence_id"]
            or old["quote"] != prior["quote"]
        ):
            raise ValueError("prior evidence mismatch")
        decision = {
            "train_example_id": key,
            "company_name": company["name"],
            "company_url": company["url"],
            "directory_record_id": company["id"],
            "prior_evidence_id": old["evidence_id"],
            "prior_content_sha256": row["content_sha256"],
        }
        if key in EXCLUDED:
            restored = older[key]
            if restored["content_sha256"] != prior["original_content_sha256"]:
                raise ValueError("pre-v3 row mismatch")
            decision.update(
                disposition="excluded_restored_v2",
                reason=EXCLUDED[key],
                restored_content_sha256=restored["content_sha256"],
            )
            row.clear()
            row.update(restored)
            decisions.append(decision)
            continue
        field, quote = PICKS[key]
        if quote not in company[field]:
            raise ValueError("missing exact context")
        binding = {
            "archive_sha256": receipt["sha256"],
            "company_id": company["id"],
            "field": field,
            "quote": quote,
        }
        new_id = "yc-directory-" + sha(canonical(binding).encode("utf-8"))
        old_payload["evidence"] = [dict(old, evidence_id=new_id, quote=quote)]
        req = ScoreRequest.model_validate(old_payload)
        if len(validate_evidence(req.evidence)) != 1:
            raise ValueError("invalid evidence")
        result = training_row(
            key,
            row["origin"],
            [
                dict(row["messages"][0]),
                {"role": "user", "content": canonical(old_payload)},
                {
                    "role": "assistant",
                    "content": canonical(score_evidence(req).model_dump(mode="json")),
                },
            ],
        )
        decision.update(
            disposition="corrected",
            field=field,
            quote=quote,
            archive_sha256=receipt["sha256"],
            corrected_evidence_id=new_id,
            scope="Archived directory claim, not independent verification.",
        )
        row.clear()
        row.update(result)
        decisions.append(decision)
    if {x["train_example_id"] for x in decisions} != set(PICKS) | set(EXCLUDED):
        raise ValueError("missing targets")
    validate_splits(splits)
    if DEST.exists() or LEDGER.exists():
        raise ValueError("destination exists")
    DEST.mkdir()
    for n, split in splits.items():
        data = jsonl(split)
        if n != "train" and sha(data) != frozen[n]:
            raise ValueError("heldout changed")
        (DEST / (n + ".jsonl")).write_bytes(data)
    LEDGER.write_bytes(jsonl(decisions))
    manifest = {
        "source_dataset": str(SOURCE.relative_to(ROOT)).replace("\\", "/"),
        "source_split_sha256": hashes,
        "restoration_source": str(PREVIOUS.relative_to(ROOT)).replace("\\", "/"),
        "restoration_source_split_sha256": older_hashes,
        "split_sha256": {n: sha((DEST / (n + ".jsonl")).read_bytes()) for n in splits},
        "archive_sha256": receipt["sha256"],
        "prior_assessment_sha256": prior_manifest["assessment_sha256"],
        "context_assessment_sha256": sha(LEDGER.read_bytes()),
        "context_corrected": len(PICKS),
        "excluded_and_restored": len(EXCLUDED),
    }
    (DEST / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    build()
