"""Archive public HN thread responses and verify prior normalized observations.

This collector uses the existing M5 gate. It does not create labels or modify
the original collection, and stops on robots, HTTP, transport, or size errors.
"""

from __future__ import annotations

import argparse
import json
import re
import time
from collections import Counter, defaultdict
from datetime import UTC, datetime
from hashlib import sha256
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import Request, build_opener
from urllib.robotparser import RobotFileParser

from fine_tuning.evidence_public_scale import collect
from scripts.docs.collect_kb import AGENT
from services.knowledge.tool_layer import ToolLayer

OUT = collect.OUT / "hn_archive"
RECEIPTS = OUT / "attempts.jsonl"
HOST = "hn.algolia.com"
LIMIT = 400_000
TOTAL_LIMIT = 15_000_000


def now():
    return datetime.now(UTC).isoformat(timespec="seconds")


def serial(obj):
    return json.dumps(obj, ensure_ascii=False, sort_keys=True, separators=(",", ":"))


def digest(data):
    return sha256(data).hexdigest()


def targets():
    data, hashes, heldout = collect.split_data()
    train = {row["id"]: row for row in data["train"]}
    groups = defaultdict(list)
    for item in collect.rows(collect.OUT / "evidence.jsonl"):
        if item["kind"] == "forum_comment":
            if item["train_example_id"] not in train or any(
                collect.canonical(item[k]) in heldout for k in ("url", "source_url")
            ):
                raise ValueError("invalid train target or held-out source")
            if item["request_url"] != collect.endpoint(
                "hackernews", item["source_url"]
            ):
                raise ValueError("unexpected thread endpoint")
            groups[item["request_url"]].append(item)
    if len(groups) != 100 or sum(map(len, groups.values())) != 300:
        raise ValueError("unexpected HN collection size")
    return dict(groups), hashes


def compare(raw, observations):
    """Match IDs and prior cleaned text, preserving the original raw response.

    Matching cleaned/truncated text is not a claim that it is verbatim raw HTML.
    """
    data = json.loads(ToolLayer.sanitize(raw.decode("utf-8", errors="strict")))
    thread_id = urlsplit(observations[0]["source_url"]).query.removeprefix("id=")
    if str(data.get("id")) != thread_id:
        raise ValueError("response thread ID does not match original post")
    children = data.get("children", [])
    by_id = {
        str(child.get("id")): child for child in children if child.get("id") is not None
    }
    if len(by_id) != sum(child.get("id") is not None for child in children):
        raise ValueError("duplicate top-level comment IDs")
    results = []
    for obs in observations:
        comment_id = urlsplit(obs["url"]).query.removeprefix("id=")
        child = by_id.get(comment_id)
        if child is None or child.get("deleted"):
            outcome = "missing_or_deleted"
        elif (
            child.get("parent_id") is not None and str(child["parent_id"]) != thread_id
        ):
            outcome = "parent_mismatch"
        elif collect.clean(child.get("text")) != obs["text"]:
            outcome = "text_mismatch"
        elif child.get("author") != obs.get("author") or child.get(
            "created_at"
        ) != obs.get("published"):
            outcome = "attribution_mismatch"
        else:
            outcome = "matched_normalized_text_and_attribution"
        results.append(
            {"observation_id": obs["id"], "comment_id": comment_id, "outcome": outcome}
        )
    return results


def append(receipt):
    OUT.mkdir(parents=True, exist_ok=True)
    with RECEIPTS.open("a", encoding="utf-8", newline="\n") as stream:
        stream.write(serial(receipt) + "\n")
        stream.flush()


def verify():
    groups, hashes = targets()
    receipts = collect.rows(RECEIPTS) if RECEIPTS.exists() else []
    counts = Counter()
    verified_threads = set()
    for receipt in receipts:
        if receipt.get("raw_sha256"):
            sha = receipt["raw_sha256"]
            if not re.fullmatch(r"[0-9a-f]{64}", sha):
                raise ValueError("invalid archive digest")
            raw = (OUT / "bodies" / (sha + ".body")).read_bytes()
            if digest(raw) != sha or len(raw) != receipt["raw_bytes"]:
                raise ValueError("archive body hash or length mismatch")
        if receipt.get("kind") != "thread" or receipt.get("outcome") != "archived":
            continue
        url = receipt["request_url"]
        if (
            url not in groups
            or url in verified_threads
            or receipt.get("status_code") != 200
        ):
            raise ValueError("unexpected or duplicate archived thread")
        body = (OUT / "bodies" / (receipt["raw_sha256"] + ".body")).read_bytes()
        if digest(body) != receipt["raw_sha256"] or len(body) != receipt["raw_bytes"]:
            raise ValueError("archive body hash or length mismatch")
        found = compare(body, groups[url])
        if found != receipt["comment_results"]:
            raise ValueError("comment verification receipt mismatch")
        counts.update(item["outcome"] for item in found)
        verified_threads.add(url)
    return {
        "threads_total": len(groups),
        "observations_total": sum(map(len, groups.values())),
        "archived_threads": len(verified_threads),
        "comment_outcomes": dict(counts),
        "receipt_count": len(receipts),
        "split_sha256": hashes,
    }


def run():
    collect.verify()
    groups, _ = targets()
    report = verify()
    previous = collect.rows(RECEIPTS) if RECEIPTS.exists() else []
    if any(r.get("status_code") in (403, 429) for r in previous):
        raise RuntimeError("prior 403/429 recorded; host remains blocked")
    done = {
        r["request_url"]
        for r in previous
        if r.get("kind") == "thread" and r.get("outcome") == "archived"
    }
    if len(done) == len(groups):
        return report
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "bodies").mkdir(exist_ok=True)
    opener = build_opener(collect.NoRedirect)
    capture = {}
    total = 0

    def transport(url):
        nonlocal total
        try:
            with opener.open(
                Request(
                    url,
                    headers={
                        "User-Agent": AGENT,
                        "Accept": "application/json, text/plain;q=0.9",
                    },
                ),
                timeout=15,
            ) as response:
                raw = response.read(min(LIMIT, TOTAL_LIMIT - total) + 1)
                total += len(raw)
                if len(raw) > LIMIT or total > TOTAL_LIMIT:
                    raise ValueError("response byte budget exceeded")
                capture[url] = (
                    raw,
                    {
                        k: response.headers.get(k)
                        for k in ("Content-Type", "ETag", "Last-Modified")
                    },
                )
                return response.status, raw.decode("utf-8", errors="strict")
        except HTTPError as exc:
            return exc.code, ""

    policies = {}
    gate = ToolLayer(
        {HOST},
        robots_allowed=lambda url: urlsplit(url).path == "/robots.txt"
        or policies[HOST].can_fetch(AGENT, url),
    )
    robots_url = f"https://{HOST}/robots.txt"
    receipt = {"kind": "robots", "request_url": robots_url, "retrieved_utc": now()}
    try:
        response = gate.fetch(robots_url, transport)
        receipt["status_code"] = response.status_code
        if response.status_code not in (200, 404):
            raise RuntimeError("robots HTTP " + str(response.status_code))
        if response.status_code == 200:
            raw, headers = capture.pop(robots_url)
            sha = digest(raw)
            path = OUT / "bodies" / (sha + ".body")
            if not path.exists():
                path.write_bytes(raw)
            receipt.update(raw_sha256=sha, raw_bytes=len(raw), response_headers=headers)
        policy = RobotFileParser()
        policy.parse(response.body.splitlines())
        policies[HOST] = policy
        receipt["outcome"] = "checked"
    except Exception as exc:
        receipt.update(outcome="failed", error=f"{type(exc).__name__}: {exc}"[:400])
        append(receipt)
        raise RuntimeError("robots check failed; no thread requests made") from exc
    append(receipt)
    last_request = time.monotonic()
    for url, observations in groups.items():
        if url in done:
            continue
        receipt = {
            "kind": "thread",
            "request_url": url,
            "retrieved_utc": now(),
            "train_example_id": observations[0]["train_example_id"],
            "observation_ids": [e["id"] for e in observations],
        }
        try:
            delay = 2.2 - (time.monotonic() - last_request)
            if delay > 0:
                time.sleep(delay)
            last_request = time.monotonic()
            response = gate.fetch(url, transport)
            receipt.update(status_code=response.status_code, retrieved_utc=now())
            if response.status_code != 200:
                raise RuntimeError("HTTP " + str(response.status_code))
            raw, headers = capture.pop(url)
            sha = digest(raw)
            path = OUT / "bodies" / (sha + ".body")
            if not path.exists():
                path.write_bytes(raw)
            receipt.update(raw_sha256=sha, raw_bytes=len(raw), response_headers=headers)
            results = compare(raw, observations)
            receipt.update(
                outcome="archived",
                raw_sha256=sha,
                raw_bytes=len(raw),
                response_headers=headers,
                comment_results=results,
            )
        except Exception as exc:
            receipt.update(outcome="failed", error=f"{type(exc).__name__}: {exc}"[:400])
            append(receipt)
            raise RuntimeError("thread collection stopped; receipt retained") from exc
        append(receipt)
    return verify()


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--verify", action="store_true")
    args = parser.parse_args()
    print(json.dumps(verify() if args.verify else run(), indent=2))


if __name__ == "__main__":
    main()
