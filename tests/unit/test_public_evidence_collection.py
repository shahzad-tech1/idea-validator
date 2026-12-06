"""Checks for the isolated, offline-verifiable public evidence collector."""

import json

import pytest

from fine_tuning.evidence_public_scale import archive_readmes as archive
from fine_tuning.evidence_public_scale.archive_readmes import matches_excerpt
from fine_tuning.evidence_public_scale.collect import canonical, endpoint, extract


def test_source_identity_collapses_github_subpages():
    assert canonical("https://github.com/Owner/Repo/blob/main/README.md") == canonical(
        "https://github.com/owner/repo"
    )
    assert canonical("https://news.ycombinator.com/item?id=123") != canonical(
        "https://news.ycombinator.com/item?id=456"
    )


def test_endpoint_rejects_unexpected_sources():
    assert (
        endpoint("hackernews", "https://news.ycombinator.com/item?id=123")
        == "https://hn.algolia.com/api/v1/items/123"
    )
    with pytest.raises(ValueError):
        endpoint("github", "https://example.com/owner/repo")


def test_comments_are_attributed_and_deleted_comments_are_ignored():
    body = json.dumps(
        {
            "children": [
                {
                    "id": 12,
                    "author": "alice",
                    "created_at": "2020-01-01",
                    "text": "<p>Useful &amp; clear</p>",
                },
                {"id": 13, "deleted": True, "text": "deleted"},
            ]
        }
    )
    result = extract("hackernews", body, "https://news.ycombinator.com/item?id=1")
    assert result == [
        {
            "kind": "forum_comment",
            "text": "Useful & clear",
            "url": "https://news.ycombinator.com/item?id=12",
            "author": "alice",
            "published": "2020-01-01",
        }
    ]


def test_company_descriptions_are_deduplicated():
    body = '<meta name="description" content="Company &amp; product"><meta property="og:description" content="Company &amp; product">'
    assert (
        len(extract("yc", body, "https://www.ycombinator.com/companies/example")) == 1
    )


def test_archive_matching_requires_exact_utf8_bytes():
    original = "A café\r\nwith constraints".encode("utf-8")
    assert matches_excerpt("café\r\nwith", original)
    assert not matches_excerpt("café\nwith", original)
    assert not matches_excerpt("caf�", original)
    assert not matches_excerpt("", original)


def test_archive_verifier_rejects_changed_source_bytes(tmp_path, monkeypatch):
    raw = b"# Project\nSupports offline use.\n"
    sha = archive.digest(raw)
    body_dir = tmp_path / "bodies"
    body_dir.mkdir()
    (body_dir / (sha + ".body")).write_bytes(raw)
    evidence = {
        "train_example_id": "example",
        "id": "original",
        "text": "Supports offline use.",
        "source_url": "https://github.com/owner/repo",
        "url": "https://github.com/owner/repo/blob/HEAD/README.md",
        "request_url": "https://raw.githubusercontent.com/owner/repo/HEAD/README.md",
    }
    input_data = {
        "idea": "Prototype the project",
        "rubric": "rubric-v1",
        "evidence": [],
    }
    row = {
        "id": "example",
        "origin": "m9_rule_teacher",
        "content_sha256": "original-hash",
        "messages": [{}, {"content": json.dumps(input_data)}],
    }
    attempt = {
        "train_example_id": "example",
        "request_url": evidence["request_url"],
        "source_url": evidence["source_url"],
        "previous_evidence_id": evidence["id"],
        "status_code": 200,
        "outcome": "verified",
        "raw_sha256": sha,
        "raw_bytes": len(raw),
        "retrieved_utc": "2026-12-04T00:00:00Z",
    }
    evidence_path = tmp_path / "evidence.jsonl"
    evidence_path.write_text(json.dumps(evidence) + "\n", encoding="utf-8")
    attempts_path = tmp_path / "attempts.jsonl"
    attempts_path.write_text(archive.serial(attempt) + "\n", encoding="utf-8")
    input_path = tmp_path / "enriched_inputs.jsonl"
    records, _ = archive.build([attempt], [evidence], {"example": row})
    assert len(records) == 1
    input_path.write_bytes(
        ("".join(archive.serial(r) + "\n" for r in records)).encode()
    )
    manifest_path = tmp_path / "manifest.json"
    hashes = {"train": "train", "validation": "validation", "test": "test"}
    manifest_path.write_text(
        json.dumps(
            {
                "inputs_sha256": archive.digest(input_path.read_bytes()),
                "attempts_sha256": archive.digest(attempts_path.read_bytes()),
                "prior_evidence_sha256": archive.digest(evidence_path.read_bytes()),
                "split_sha256": hashes,
            }
        ),
        encoding="utf-8",
    )
    for name, value in [
        ("OUT", tmp_path),
        ("EVIDENCE", evidence_path),
        ("ATTEMPTS", attempts_path),
        ("INPUTS", input_path),
        ("MANIFEST", manifest_path),
    ]:
        monkeypatch.setattr(archive, name, value)
    monkeypatch.setattr(archive, "verify_previous", lambda: None)
    monkeypatch.setattr(
        archive, "split_data", lambda: ({"train": [row]}, hashes, set())
    )
    archive.verify()
    (body_dir / (sha + ".body")).write_bytes(b"tampered")
    with pytest.raises(ValueError, match="archive hash"):
        archive.verify()
