"""Archive refetched README bytes and build unlabelled, byte-verified inputs."""

from __future__ import annotations

import json
import re
import sys
import time
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, build_opener
from urllib.robotparser import RobotFileParser

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from fine_tuning.evidence_public_scale.collect import (  # noqa: E402
    AGENT,
    NoRedirect,
    canonical,
    digest,
    rows,
    split_data,
)
from fine_tuning.evidence_public_scale.collect_readmes import (  # noqa: E402
    EVIDENCE,
    HOST,
    LIMIT,
    TOTAL_LIMIT,
)
from fine_tuning.evidence_public_scale.collect_readmes import (
    verify as verify_previous,
)
from services.knowledge.tool_layer import ToolLayer  # noqa: E402
from services.shared.schemas import ScoreRequest  # noqa: E402
from services.workflow_providers import validate_evidence  # noqa: E402

OUT = Path(__file__).resolve().parent / "readme_archive"
ATTEMPTS = OUT / "attempts.jsonl"
INPUTS = OUT / "enriched_inputs.jsonl"
MANIFEST = OUT / "manifest.json"


def serial(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def matches_excerpt(text, raw):
    return bool(text) and text.encode("utf-8") in raw


def build(attempts, original, train):
    records, excluded = [], Counter()
    previous = {e["train_example_id"]: e for e in original}
    for a in attempts:
        if a["outcome"] != "verified":
            excluded[a["outcome"]] += 1
            continue
        e = previous[a["train_example_id"]]
        row = train[a["train_example_id"]]
        payload = json.loads(row["messages"][1]["content"])
        payload["evidence"].append(
            {
                "evidence_id": "readme:" + e["id"],
                "card_id": row["id"],
                "quote": e["text"],
                "source": "github_readme",
                "platform": "github",
                "url": e["url"],
                "retrieved_at": a["retrieved_utc"],
            }
        )
        try:
            req = ScoreRequest.model_validate(payload)
            if len(validate_evidence(req.evidence)) != len(req.evidence):
                raise ValueError("duplicate source identity")
        except ValueError:
            excluded["input_validation_failed"] += 1
            continue
        records.append(
            {
                "train_example_id": row["id"],
                "original_content_sha256": row["content_sha256"],
                "input": payload,
                "input_sha256": digest(serial(payload).encode()),
                "readme_evidence_id": e["id"],
                "archive_sha256": a["raw_sha256"],
                "review_status": "unreviewed",
            }
        )
    return records, excluded


def verify():
    verify_previous()
    data, hashes, heldout = split_data()
    original = rows(EVIDENCE)
    targets = {e["train_example_id"]: e for e in original}
    train = {r["id"]: r for r in data["train"] if r.get("origin") == "m9_rule_teacher"}
    attempts = rows(ATTEMPTS)
    if len(targets) != len(original) or len(
        {a["train_example_id"] for a in attempts}
    ) != len(attempts):
        raise ValueError("duplicate target or receipt")
    for a in attempts:
        e = targets.get(a["train_example_id"])
        if (
            not e
            or a["request_url"] != e["request_url"]
            or a["source_url"] != e["source_url"]
            or a["previous_evidence_id"] != e["id"]
            or canonical(e["url"]) in heldout
        ):
            raise ValueError("receipt does not match prior train evidence")
        if a["outcome"] in ("verified", "excerpt_mismatch"):
            if a.get("status_code") != 200:
                raise ValueError("archive missing successful HTTP status")
            if not re.fullmatch(r"[0-9a-f]{64}", a["raw_sha256"]):
                raise ValueError("invalid archive digest")
            path = OUT / "bodies" / (a["raw_sha256"] + ".body")
            raw = path.read_bytes()
            if digest(raw) != a["raw_sha256"] or len(raw) != a["raw_bytes"]:
                raise ValueError("archive hash or size mismatch")
            matches = matches_excerpt(e["text"], raw)
            if matches != (a["outcome"] == "verified"):
                raise ValueError("excerpt verification mismatch")
    records, excluded = build(attempts, original, train)
    expected = "".join(serial(r) + "\n" for r in records).encode("utf-8")
    if INPUTS.read_bytes() != expected:
        raise ValueError("enriched inputs do not match receipts and train input")
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    if (
        manifest["inputs_sha256"] != digest(expected)
        or manifest["attempts_sha256"] != digest(ATTEMPTS.read_bytes())
        or manifest["prior_evidence_sha256"] != digest(EVIDENCE.read_bytes())
        or manifest["split_sha256"] != hashes
    ):
        raise ValueError("manifest hash mismatch")
    print(
        json.dumps(
            {
                "targets": len(targets),
                "processed": len(attempts),
                "outcomes": dict(Counter(a["outcome"] for a in attempts)),
                "inputs": len(records),
                "excluded": dict(excluded),
                "archive_body_bytes": sum(a.get("raw_bytes", 0) for a in attempts),
                "inputs_sha256": digest(expected),
                "split_sha256": hashes,
            },
            indent=2,
        )
    )


def main():
    verify_previous()
    data, hashes, heldout = split_data()
    train = {r["id"]: r for r in data["train"] if r.get("origin") == "m9_rule_teacher"}
    original = rows(EVIDENCE)
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "bodies").mkdir(exist_ok=True)
    previous = rows(ATTEMPTS) if ATTEMPTS.exists() else []
    done = {a["train_example_id"] for a in previous}
    blocked = any(a.get("status_code") in (403, 429) for a in previous)
    policies, captured = {}, {}
    total = 0
    opener = build_opener(NoRedirect)

    def transport(url):
        nonlocal total
        if total >= TOTAL_LIMIT:
            raise ValueError("total response byte budget exhausted")
        try:
            with opener.open(
                Request(url, headers={"User-Agent": AGENT}), timeout=15
            ) as resp:
                raw = resp.read(min(LIMIT, TOTAL_LIMIT - total) + 1)
                total += len(raw)
                if len(raw) > LIMIT or total > TOTAL_LIMIT:
                    raise ValueError("response exceeds byte budget")
                captured[url] = (
                    raw,
                    {
                        k: resp.headers.get(k)
                        for k in ("Content-Type", "ETag", "Last-Modified")
                    },
                )
                return resp.status, raw.decode("utf-8", errors="replace")
        except HTTPError as exc:
            return exc.code, ""

    gate = ToolLayer(
        {HOST},
        robots_allowed=lambda u: u.endswith("/robots.txt")
        or policies[HOST].can_fetch(AGENT, u),
    )
    if not blocked:
        response = gate.fetch("https://" + HOST + "/robots.txt", transport)
        if response.status_code not in (200, 404):
            raise RuntimeError("robots HTTP " + str(response.status_code))
        policy = RobotFileParser()
        policy.parse(response.body.splitlines())
        policies[HOST] = policy
    last = 0.0
    with ATTEMPTS.open("a", encoding="utf-8", newline="\n") as af:
        for e in original:
            id_ = e["train_example_id"]
            if id_ in done:
                continue
            a = {
                "train_example_id": id_,
                "source_url": e["source_url"],
                "request_url": e["request_url"],
                "previous_evidence_id": e["id"],
                "retrieved_utc": datetime.now(UTC).isoformat(timespec="seconds"),
            }
            if blocked:
                a["outcome"] = "skipped_host_blocked"
            else:
                try:
                    if id_ not in train or canonical(e["url"]) in heldout:
                        raise ValueError("invalid or held-out target")
                    delay = 2.2 - (time.monotonic() - last)
                    if delay > 0:
                        time.sleep(delay)
                    last = time.monotonic()
                    response = gate.fetch(e["request_url"], transport)
                    a["retrieved_utc"] = datetime.now(UTC).isoformat(timespec="seconds")
                    a["status_code"] = response.status_code
                    if response.status_code in (403, 429):
                        blocked = True
                    if response.status_code != 200:
                        raise ValueError("HTTP " + str(response.status_code))
                    raw, headers = captured.pop(e["request_url"])
                    sha = digest(raw)
                    (OUT / "bodies" / (sha + ".body")).write_bytes(raw)
                    a.update(
                        raw_sha256=sha,
                        raw_bytes=len(raw),
                        response_headers=headers,
                        outcome="verified"
                        if matches_excerpt(e["text"], raw)
                        else "excerpt_mismatch",
                    )
                except Exception as exc:
                    a.update(outcome="failed", error=str(exc)[:300])
            af.write(serial(a) + "\n")
            af.flush()
            done.add(id_)
            print(
                serial(
                    {"processed": len(done), "outcome": a["outcome"], "bytes": total}
                ),
                flush=True,
            )
    attempts = rows(ATTEMPTS)
    records, _ = build(attempts, original, train)
    raw_inputs = "".join(serial(r) + "\n" for r in records).encode("utf-8")
    INPUTS.write_bytes(raw_inputs)
    MANIFEST.write_text(
        json.dumps(
            {
                "inputs_sha256": digest(raw_inputs),
                "attempts_sha256": digest(ATTEMPTS.read_bytes()),
                "prior_evidence_sha256": digest(EVIDENCE.read_bytes()),
                "split_sha256": hashes,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )
    verify()


if __name__ == "__main__":
    verify() if sys.argv[1:] == ["--verify"] else main()
