"""Correct selected YC scorer inputs using archived directory record fields."""

import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from fine_tuning.dataset import canonical, jsonl, training_row, validate_splits
from fine_tuning.evidence_public_scale.collect import canonical as url_key
from fine_tuning.evidence_public_scale.collect import rows, split_data
from services.shared.schemas import ScoreRequest
from services.workflow_providers import score_evidence, validate_evidence

HERE = Path(__file__).resolve().parent
SOURCE = ROOT / "fine_tuning/data/t06-public-hn-context-corrected-v2-final"
DEST = ROOT / "fine_tuning/data/t06-public-yc-context-corrected-v2"
SELECTION = HERE / "selection-v2.jsonl"
SELECT = set(
    """
909a844133fc2ff934dc5311 6c154d07d02f0dffcb9c8422
4d8c80216b0474e3c1f6141a 928c5a8868fec42218945f89
c0cbdb1b1e36016d3c0fa140 3bb98253522de7bccdc16b4c
05df5c1992025a5638d137c8 aef2f6a0c46055057b028ffc
ace43f0c80a64ac65d317416 99826a5b91b65a4681e82fc5
1cbe68d3d0ba8f416e36ade0 ea9e47ceff8370455f02ead0
ff15acc68347c491afc2c0c2 da4bac2699aaf6da0604b591
a84cae713fab3d05ef9c2a6a 0357bfe29f40236e12275012
4407c354ed687487d571504c cc8ec85132615894da32fba2
c80917ac35049793108ee1f4 af056deeef56dd7d59073119
9f76635f00ace4f5995c96ed c27873723a781b8d52e7683a
d54dfa2a5ad970f7f529a149 b9d19b476972f611f7967161
4b5f0631b6f36a9fd9360d1d 82df2f56be7fb399531646d3
d63764cf7e0575a3fdd75253 ec5700a7c28c534e0229c973
a2c5a1cc8af5a17b9c09edc4 8e57f7bc7f23c952a3b3ac93
e1b05a74ff4c2fb909500efd 9936c0fbc1a267cf9a5f3d98
c9abd0d3d8e486e0ada22571 cedf4cca3db836a1128991d3
""".split()
)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def build():
    _, frozen_hashes, heldout = split_data()
    source_manifest = json.loads((SOURCE / "manifest.json").read_text(encoding="utf-8"))
    hashes = {
        n: sha((SOURCE / (n + ".jsonl")).read_bytes())
        for n in ("train", "validation", "test")
    }
    if any(hashes[n] != source_manifest["splits"][n]["sha256"] for n in hashes):
        raise ValueError("source dataset hash mismatch")
    if any(hashes[n] != frozen_hashes[n] for n in ("validation", "test")):
        raise ValueError("source held-out split changed")
    splits = {n: rows(SOURCE / (n + ".jsonl")) for n in hashes}
    receipt = json.loads((HERE / "receipts.json").read_text(encoding="utf-8"))[-1]
    raw = (HERE / "bodies" / (receipt["sha256"] + ".body")).read_bytes()
    if (
        receipt["status"] != 200
        or sha(raw) != receipt["sha256"]
        or len(raw) != receipt["bytes"]
    ):
        raise ValueError("archive receipt mismatch")
    if url_key(receipt["url"]) in heldout:
        raise ValueError("archive URL occurs in held-out splits")
    companies = json.loads(raw)
    by_url = {}
    for company in companies:
        url = company.get("url")
        if url in by_url:
            raise ValueError("duplicate directory company URL")
        by_url[url] = company
    records = []
    for row in splits["train"]:
        if row["id"] not in SELECT:
            continue
        original = json.loads(row["messages"][1]["content"])
        old = original["evidence"][0]
        company = by_url[old["url"]]
        quote = company["one_liner"].strip()
        idea = original["idea"]["text"]
        if (
            row["origin"] != "m9_rule_teacher"
            or row["hand_checked"]
            or old["source"] != "yc"
        ):
            raise ValueError("unexpected training target")
        if url_key(company["url"]) in heldout or quote not in idea or not quote:
            raise ValueError("company overlap or quote mismatch")
        if "\u2026" in quote or "\n" in quote:
            raise ValueError("truncated or multiline quote")
        binding = {
            "archive_sha256": receipt["sha256"],
            "company_id": company["id"],
            "field": "one_liner",
            "quote": quote,
        }
        new_id = "yc-directory-" + sha(canonical(binding).encode("utf-8"))
        evidence = dict(
            old,
            evidence_id=new_id,
            quote=quote,
            source="yc_oss_directory",
            platform="yc",
            url=receipt["url"],
            retrieved_at=receipt["retrieved_utc"],
        )
        original["evidence"] = [evidence]
        request = ScoreRequest.model_validate(original)
        if len(validate_evidence(request.evidence)) != 1:
            raise ValueError("evidence validation failed")
        answer = score_evidence(request)
        original_hash = row["content_sha256"]
        updated = training_row(
            row["id"],
            row["origin"],
            [
                dict(row["messages"][0]),
                {"role": "user", "content": canonical(original)},
                {
                    "role": "assistant",
                    "content": canonical(answer.model_dump(mode="json")),
                },
            ],
        )
        row.clear()
        row.update(updated)
        records.append(
            {
                "train_example_id": row["id"],
                "company_name": company["name"],
                "company_url": company["url"],
                "directory_record_id": company["id"],
                "field": "one_liner",
                "quote": quote,
                "archive_sha256": receipt["sha256"],
                "original_evidence_id": old["evidence_id"],
                "corrected_evidence_id": new_id,
                "source_url": receipt["url"],
                "original_content_sha256": original_hash,
                "scope": "Directory description; neither independent evidence nor proof of demand or quality.",
            }
        )
    if {r["train_example_id"] for r in records} != SELECT:
        raise ValueError("missing selected targets")
    validate_splits(splits)
    if DEST.exists():
        raise ValueError("destination already exists")
    DEST.mkdir()
    for name, split_rows in splits.items():
        data = jsonl(split_rows)
        if name != "train" and sha(data) != hashes[name]:
            raise ValueError("held-out bytes changed")
        (DEST / (name + ".jsonl")).write_bytes(data)
    if SELECTION.exists():
        raise ValueError("selection already exists")
    SELECTION.write_bytes(jsonl(records))
    manifest = {
        "source_dataset": str(SOURCE.relative_to(ROOT)).replace("\\", "/"),
        "source_split_sha256": hashes,
        "split_sha256": {n: sha((DEST / (n + ".jsonl")).read_bytes()) for n in splits},
        "records": len(records),
        "archive_sha256": receipt["sha256"],
        "selection_sha256": sha(SELECTION.read_bytes()),
        "method": "Selected directory fields replace constructed quotes; local rule scorer regenerated; no human review or external model call.",
    }
    (DEST / "manifest.json").write_text(
        json.dumps(manifest, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(manifest, indent=2))


if __name__ == "__main__":
    build()
