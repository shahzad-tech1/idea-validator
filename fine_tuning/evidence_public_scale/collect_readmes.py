"""Independent README pass; never modifies the first pass or its receipts."""

import json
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
    OUT,
    NoRedirect,
    canonical,
    digest,
    rows,
    split_data,
)
from services.knowledge.tool_layer import ToolLayer  # noqa: E402

HOST = "raw.githubusercontent.com"
LIMIT = 100_000
TOTAL_LIMIT = 8_000_000
ATTEMPTS = OUT / "readme_attempts.jsonl"
EVIDENCE = OUT / "readme_evidence.jsonl"


def targets():
    data, _, heldout = split_data()
    result = {}
    for row in data["train"]:
        if row.get("origin") != "m9_rule_teacher":
            continue
        ev = json.loads(row["messages"][1]["content"])["evidence"][0]
        if ev["source"] == "github":
            result[row["id"]] = ev["url"]
    return result, heldout


def verify():
    target, heldout = targets()
    attempts = rows(ATTEMPTS)
    evidence = rows(EVIDENCE)
    by_id = {a["train_example_id"]: a for a in attempts}
    if len(by_id) != len(attempts) or len({e["id"] for e in evidence}) != len(evidence):
        raise ValueError("duplicate attempt or evidence")
    for a in attempts:
        repo = target.get(a["train_example_id"])
        if not repo or a["source_url"] != repo or canonical(repo) in heldout:
            raise ValueError("invalid or held-out target")
        if (
            a["request_url"]
            != "https://" + HOST + repo[len("https://github.com") :] + "/HEAD/README.md"
        ):
            raise ValueError("invalid request URL")
    for e in evidence:
        a = by_id.get(e["train_example_id"])
        if (
            not a
            or a["outcome"] != "collected"
            or any(
                e[k] != a[k]
                for k in (
                    "source_url",
                    "request_url",
                    "retrieved_utc",
                    "m5_body_sha256",
                )
            )
        ):
            raise ValueError("evidence without matching receipt")
        if (
            e["url"] != e["source_url"] + "/blob/HEAD/README.md"
            or canonical(e["url"]) in heldout
        ):
            raise ValueError("invalid or held-out source")
        if (
            e["id"]
            != digest(
                (e["train_example_id"] + "\n" + e["url"] + "\n" + e["text"]).encode()
            )[:24]
        ):
            raise ValueError("evidence ID mismatch")
    counts = Counter(e["train_example_id"] for e in evidence)
    if any(
        counts[a["train_example_id"]] != (1 if a["outcome"] == "collected" else 0)
        for a in attempts
    ):
        raise ValueError("receipt count mismatch")
    report = {
        "targets": len(target),
        "attempted": len(attempts),
        "outcomes": dict(Counter(a["outcome"] for a in attempts)),
        "records": len(evidence),
        "evidence_sha256": digest(EVIDENCE.read_bytes()),
        "attempts_sha256": digest(ATTEMPTS.read_bytes()),
    }
    print(json.dumps(report, indent=2))


def main():
    target, heldout = targets()
    previous = rows(ATTEMPTS) if ATTEMPTS.exists() else []
    done = {r["train_example_id"] for r in previous}
    blocked = any(r.get("status_code") in (403, 429) for r in previous)
    opener = build_opener(NoRedirect)
    total = 0

    def transport(url):
        nonlocal total
        if total >= TOTAL_LIMIT:
            raise ValueError("total response byte budget exhausted")
        try:
            with opener.open(
                Request(url, headers={"User-Agent": AGENT}), timeout=15
            ) as response:
                body = response.read(min(LIMIT, TOTAL_LIMIT - total) + 1)
                total += len(body)
                if len(body) > LIMIT or total > TOTAL_LIMIT:
                    raise ValueError("response exceeds byte budget")
                return response.status, body.decode("utf-8", errors="replace")
        except HTTPError as exc:
            return exc.code, ""

    policies = {}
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
    with (
        ATTEMPTS.open("a", encoding="utf-8", newline="\n") as af,
        EVIDENCE.open("a", encoding="utf-8", newline="\n") as ef,
    ):
        for id_, repo in target.items():
            if id_ in done:
                continue
            url = (
                "https://"
                + HOST
                + repo[len("https://github.com") :]
                + "/HEAD/README.md"
            )
            attempt = {
                "train_example_id": id_,
                "source_url": repo,
                "request_url": url,
                "retrieved_utc": datetime.now(UTC).isoformat(timespec="seconds"),
            }
            if blocked:
                attempt.update(
                    outcome="skipped_host_blocked",
                    error="prior HTTP 403 or 429; no request made",
                )
                af.write(json.dumps(attempt, ensure_ascii=False, sort_keys=True) + "\n")
                af.flush()
                done.add(id_)
                continue
            try:
                if canonical(repo) in heldout:
                    raise ValueError("source overlaps held-out URL")
                delay = 2.2 - (time.monotonic() - last)
                if delay > 0:
                    time.sleep(delay)
                last = time.monotonic()
                response = gate.fetch(url, transport)
                attempt["status_code"] = response.status_code
                attempt["retrieved_utc"] = datetime.now(UTC).isoformat(
                    timespec="seconds"
                )
                if response.status_code in (403, 429):
                    blocked = True
                if response.status_code != 200:
                    raise ValueError("HTTP " + str(response.status_code))
                attempt["m5_body_sha256"] = digest(response.body.encode("utf-8"))
                text = response.body.strip()[:2400]
                if not text:
                    raise ValueError("empty README")
                link = repo + "/blob/HEAD/README.md"
                record = {
                    "id": digest((id_ + "\n" + link + "\n" + text).encode())[:24],
                    "train_example_id": id_,
                    "source_url": repo,
                    "request_url": url,
                    "url": link,
                    "retrieved_utc": attempt["retrieved_utc"],
                    "m5_body_sha256": attempt["m5_body_sha256"],
                    "kind": "readme_excerpt",
                    "text": text,
                    "truncated": len(response.body.strip()) > len(text),
                }
                ef.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n")
                ef.flush()
                attempt["outcome"] = "collected"
            except Exception as exc:
                attempt["outcome"] = "failed"
                attempt["error"] = str(exc)[:300]
            af.write(json.dumps(attempt, ensure_ascii=False, sort_keys=True) + "\n")
            af.flush()
            done.add(id_)
            print(
                json.dumps(
                    {"done": len(done), "outcome": attempt["outcome"], "bytes": total}
                ),
                flush=True,
            )
    verify()


if __name__ == "__main__":
    verify() if sys.argv[1:] == ["--verify"] else main()
