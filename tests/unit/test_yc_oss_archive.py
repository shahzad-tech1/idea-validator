import hashlib
import json
from pathlib import Path

import pytest

from fine_tuning.yc_oss_archive import ARCHIVE_URL, verify_company_evidence

ARCHIVE_DIR = Path("fine_tuning/evidence_public_scale/yc_alternative")


@pytest.fixture(scope="module")
def archived():
    receipt = json.loads((ARCHIVE_DIR / "receipts.json").read_text(encoding="utf-8"))[
        -1
    ]
    body = (ARCHIVE_DIR / "bodies" / (receipt["sha256"] + ".body")).read_bytes()
    return body, receipt


@pytest.fixture
def mapping():
    return json.loads(
        (ARCHIVE_DIR / "selection-v2.jsonl").read_text(encoding="utf-8").splitlines()[0]
    )


def verify(archived, mapping, *, url=ARCHIVE_URL, quote=None):
    verify_company_evidence(
        archive=archived[0],
        receipt=archived[1],
        mapping=mapping,
        evidence_url=url,
        quote=mapping["quote"] if quote is None else quote,
    )


@pytest.mark.parametrize(
    "ledger",
    ["selection-v2.jsonl", "assessment-v3.jsonl", "context-assessment-v4.jsonl"],
)
def test_existing_provenance_ledgers(archived, ledger):
    items = [
        json.loads(line)
        for line in (ARCHIVE_DIR / ledger).read_text(encoding="utf-8").splitlines()
    ]
    item = next(item for item in items if "archive_sha256" in item and "field" in item)
    verify(archived, item)
    verify(archived, item, url=item["company_url"])


@pytest.mark.parametrize(
    "key,value",
    [
        ("directory_record_id", 498),
        ("company_url", "https://www.ycombinator.com/companies/heap"),
        ("field", "long_description"),
        ("archive_sha256", "0" * 64),
    ],
)
def test_rejects_wrong_record_url_field_or_digest(archived, mapping, key, value):
    mapping[key] = value
    with pytest.raises(ValueError):
        verify(archived, mapping)


def test_rejects_wrong_citation_and_quote(archived, mapping):
    with pytest.raises(ValueError):
        verify(archived, mapping, url="https://www.ycombinator.com/companies/heap")
    with pytest.raises(ValueError):
        verify(archived, mapping, quote="different quote")
    mapping["quote"] = "different quote"
    with pytest.raises(ValueError, match="absent"):
        verify(archived, mapping)


def test_corrupt_body_or_receipt_rejected(archived, mapping):
    with pytest.raises(ValueError, match="receipt or digest"):
        verify((archived[0] + b" ", archived[1]), mapping)
    for change in (
        {"bytes": len(archived[0]) + 1},
        {"url": "https://example.com"},
        {"status": 404},
    ):
        with pytest.raises(ValueError, match="receipt or digest"):
            verify((archived[0], {**archived[1], **change}), mapping)


@pytest.mark.parametrize(
    "records",
    [
        [
            {
                "id": 1,
                "url": "https://www.ycombinator.com/companies/a",
                "one_liner": "same",
            },
            {
                "id": 1,
                "url": "https://www.ycombinator.com/companies/b",
                "one_liner": "same",
            },
        ],
        [
            {
                "id": 1,
                "url": "https://www.ycombinator.com/companies/a",
                "one_liner": "same",
            },
            {
                "id": 2,
                "url": "https://www.ycombinator.com/companies/a",
                "one_liner": "same",
            },
        ],
    ],
)
def test_duplicate_ids_or_urls_fail_closed(records):
    body = json.dumps(records).encode()
    sha = hashlib.sha256(body).hexdigest()
    receipt = {"sha256": sha, "bytes": len(body), "status": 200, "url": ARCHIVE_URL}
    mapping = {
        "archive_sha256": sha,
        "directory_record_id": 1,
        "company_url": records[0]["url"],
        "field": "one_liner",
        "quote": "same",
    }
    with pytest.raises(ValueError, match="ambiguous"):
        verify((body, receipt), mapping)
