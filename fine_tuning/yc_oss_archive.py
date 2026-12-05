"""Offline verification of a company-specific quote in the YC OSS archive.

This module is independent of the dimension labeler.  Callers supply the
archived bytes, collection receipt, provenance mapping, and cited evidence.
"""

from __future__ import annotations

import hashlib
import json
import re
from typing import Any, Mapping

ARCHIVE_URL = "https://yc-oss.github.io/api/companies/all.json"


def _unique_object(pairs: list[tuple[str, Any]]) -> dict[str, Any]:
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("ambiguous YC archive JSON object")
        result[key] = value
    return result


def verify_company_evidence(
    *,
    archive: bytes,
    receipt: Mapping[str, Any],
    mapping: Mapping[str, Any],
    evidence_url: str,
    quote: str,
) -> None:
    """Verify a manifest mapping against its receipt, bytes, record and field.

    The mapping uses the existing selection ledger keys: archive_sha256,
    directory_record_id, field, company_url and quote.  Evidence may cite the
    aggregate URL (as existing datasets do) or the matching company URL.
    """
    if (
        not isinstance(archive, bytes)
        or not isinstance(receipt, Mapping)
        or not isinstance(mapping, Mapping)
    ):
        raise ValueError("invalid YC archive inputs")
    sha = mapping.get("archive_sha256")
    if (
        not isinstance(sha, str)
        or not re.fullmatch(r"[0-9a-f]{64}", sha)
        or receipt.get("sha256") != sha
        or hashlib.sha256(archive).hexdigest() != sha
        or type(receipt.get("bytes")) is not int
        or receipt["bytes"] != len(archive)
        or type(receipt.get("status")) is not int
        or receipt["status"] != 200
        or receipt.get("url") != ARCHIVE_URL
    ):
        raise ValueError("YC archive receipt or digest mismatch")
    record_id, field, company_url = (
        mapping.get("directory_record_id"),
        mapping.get("field"),
        mapping.get("company_url"),
    )
    if (
        type(record_id) is not int
        or record_id <= 0
        or not isinstance(field, str)
        or not field
        or not isinstance(company_url, str)
        or not re.fullmatch(
            r"https://www\.ycombinator\.com/companies/[a-z0-9][a-z0-9_-]*", company_url
        )
        or not isinstance(quote, str)
        or not quote.strip()
        or mapping.get("quote") != quote
        or evidence_url not in (ARCHIVE_URL, company_url)
    ):
        raise ValueError("invalid YC company evidence mapping")
    try:
        companies = json.loads(archive, object_pairs_hook=_unique_object)
    except (ValueError, UnicodeError) as exc:
        raise ValueError("invalid or ambiguous YC archive JSON") from exc
    if not isinstance(companies, list) or any(
        not isinstance(record, dict) for record in companies
    ):
        raise ValueError("invalid YC archive records")
    by_id = [
        record
        for record in companies
        if type(record.get("id")) is int and record["id"] == record_id
    ]
    by_url = [record for record in companies if record.get("url") == company_url]
    if len(by_id) != 1 or len(by_url) != 1 or by_id[0] is not by_url[0]:
        raise ValueError("YC company record ID or URL mismatch or ambiguous")
    value = by_id[0].get(field)
    if not isinstance(value, str) or quote not in value:
        raise ValueError("YC quote absent from mapped company field")
