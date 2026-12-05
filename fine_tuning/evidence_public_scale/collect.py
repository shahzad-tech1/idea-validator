"""Bounded public-source enrichment, separate from the frozen model datasets."""

from __future__ import annotations

import hashlib
import html
import json
import re
import sys
import time
from collections import Counter
from datetime import UTC, datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
from urllib.robotparser import RobotFileParser

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from scripts.docs.collect_kb import AGENT  # noqa: E402
from services.knowledge.tool_layer import ToolLayer  # noqa: E402

OUT = Path(__file__).resolve().parent
SPLITS = ROOT / "fine_tuning/data/t06-scorer-300-evidence"
HOSTS = {"api.github.com", "hn.algolia.com", "www.ycombinator.com"}
MAX_BODY = 400_000
MAX_TOTAL = 15_000_000


def digest(b):
    return hashlib.sha256(b).hexdigest()


def rows(path):
    return [
        json.loads(x)
        for x in path.read_text(encoding="utf-8-sig").splitlines()
        if x.strip()
    ]


def canonical(url):
    p = urlsplit(url)
    host = (p.hostname or "").lower().removeprefix("www.")
    path = p.path.rstrip("/").lower()
    if host == "news.ycombinator.com":
        return host + path + "?" + p.query.lower()
    # GitHub subpages represent the same repository for isolation purposes.
    if host == "github.com":
        path = "/".join(path.split("/")[:3])
    return host + path


def split_data():
    manifest = json.loads((SPLITS / "manifest.json").read_text(encoding="utf-8"))
    data = {}
    hashes = {}
    for name in ("train", "validation", "test"):
        path = SPLITS / (name + ".jsonl")
        hashes[name] = digest(path.read_bytes())
        if hashes[name] != manifest["splits"][name]["sha256"]:
            raise ValueError("split hash mismatch: " + name)
        data[name] = rows(path)
    ids = [{r["id"] for r in data[n]} for n in data]
    if any(ids[i] & ids[j] for i in range(3) for j in range(i)):
        raise ValueError("split IDs overlap")
    heldout = json.dumps(data["validation"] + data["test"]).lower().replace("\\/", "/")
    urls = re.findall(r'https?://[^\s"\\<>]+', heldout)
    return data, hashes, {canonical(u) for u in urls}


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


class Meta(HTMLParser):
    def __init__(self):
        super().__init__()
        self.descriptions = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "meta" and (
            attrs.get("name", "").lower() == "description"
            or attrs.get("property", "").lower() == "og:description"
        ):
            self.descriptions.append(attrs.get("content", ""))


def clean(text):
    return " ".join(html.unescape(re.sub(r"<[^>]*>", " ", text or "")).split())[:1200]


def extract(source, body, source_url):
    """Return direct source statements, never inferred claims or scores."""
    if source == "hackernews":
        data = json.loads(body)
        candidates = []
        for item in data.get("children", []):
            text = clean(item.get("text"))
            if text and item.get("id") and not item.get("deleted"):
                candidates.append(
                    {
                        "kind": "forum_comment",
                        "text": text,
                        "url": "https://news.ycombinator.com/item?id="
                        + str(item["id"]),
                        "author": item.get("author"),
                        "published": item.get("created_at"),
                    }
                )
        return candidates[:3]
    if source == "github":
        data = json.loads(body)
        fields = {
            k: data.get(k)
            for k in (
                "description",
                "language",
                "topics",
                "created_at",
                "updated_at",
                "archived",
                "stargazers_count",
                "open_issues_count",
            )
        }
        if isinstance(data.get("license"), dict):
            fields["license"] = data["license"].get("spdx_id")
        return [
            {
                "kind": "repository_metadata",
                "text": json.dumps(fields, ensure_ascii=False, sort_keys=True),
                "url": source_url,
                "author": data.get("full_name"),
                "published": data.get("created_at"),
            }
        ]
    parser = Meta()
    parser.feed(body)
    unique = list(dict.fromkeys(clean(v) for v in parser.descriptions if clean(v)))
    return [
        {
            "kind": "company_page_description",
            "text": value,
            "url": source_url,
            "author": None,
            "published": None,
        }
        for value in unique[:2]
    ]


def endpoint(source, url):
    p = urlsplit(url)
    if source == "github" and p.hostname == "github.com":
        return "https://api.github.com/repos" + p.path.rstrip("/")
    if (
        source == "hackernews"
        and p.hostname == "news.ycombinator.com"
        and re.fullmatch(r"id=\d+", p.query)
    ):
        return "https://hn.algolia.com/api/v1/items/" + p.query[3:]
    if (
        source == "yc"
        and p.hostname == "www.ycombinator.com"
        and p.path.startswith("/companies/")
    ):
        return url
    raise ValueError("unexpected original source URL")


def main():
    data, hashes, heldout = split_data()
    targets = [r for r in data["train"] if r.get("origin") == "m9_rule_teacher"]
    if len(targets) != 300:
        raise ValueError("expected exactly 300 scorer targets")
    # Rotate source groups to keep below M5's per-domain rate limit.
    groups = {s: [] for s in ("hackernews", "github", "yc")}
    for row in targets:
        ev = json.loads(row["messages"][1]["content"])["evidence"][0]
        groups[ev["source"]].append((row, ev))
    ordered = [
        group[i]
        for i in range(max(map(len, groups.values())))
        for group in groups.values()
        if i < len(group)
    ]
    evidence_path, attempts_path = OUT / "evidence.jsonl", OUT / "attempts.jsonl"
    previous = rows(attempts_path) if attempts_path.exists() else []
    done = {x["train_example_id"] for x in previous}
    policies = {}
    total = 0
    opener = build_opener(NoRedirect)

    def transport(url):
        nonlocal total
        if total >= MAX_TOTAL:
            raise RuntimeError("total response byte budget exhausted")
        try:
            with opener.open(
                Request(
                    url,
                    headers={
                        "User-Agent": AGENT,
                        "Accept": "application/json, text/html;q=0.9",
                    },
                ),
                timeout=15,
            ) as response:
                raw = response.read(min(MAX_BODY, MAX_TOTAL - total) + 1)
                total += len(raw)
                if len(raw) > MAX_BODY or total > MAX_TOTAL:
                    raise ValueError("response exceeds byte budget")
                return response.status, raw.decode("utf-8", errors="replace")
        except HTTPError as exc:
            return exc.code, ""

    gate = ToolLayer(
        HOSTS,
        robots_allowed=lambda u: urlsplit(u).path == "/robots.txt"
        or policies[urlsplit(u).hostname].can_fetch(AGENT, u),
    )
    # Respect rate/permission responses across restarts, including robots requests.
    blocked = {
        urlsplit(a.get("request_url", "")).hostname
        for a in previous
        if a.get("status_code") in (403, 429)
    }
    unavailable = {}
    for host in sorted(HOSTS):
        if host in blocked:
            continue
        try:
            response = gate.fetch("https://" + host + "/robots.txt", transport)
            if response.status_code not in (200, 404):
                raise RuntimeError("robots HTTP " + str(response.status_code))
            policy = RobotFileParser()
            policy.parse(response.body.splitlines())
            policies[host] = policy
        except Exception as exc:
            unavailable[host] = str(exc)
    last = {}
    with (
        evidence_path.open("a", encoding="utf-8", newline="\n") as ef,
        attempts_path.open("a", encoding="utf-8", newline="\n") as af,
    ):
        for row, ev in ordered:
            if row["id"] in done:
                continue
            source, source_url = ev["source"], ev["url"]
            attempt = {
                "train_example_id": row["id"],
                "source": source,
                "source_url": source_url,
                "retrieved_utc": datetime.now(UTC).isoformat(timespec="seconds"),
            }
            try:
                if canonical(source_url) in heldout:
                    raise ValueError("source overlaps held-out URL")
                url = endpoint(source, source_url)
                attempt["request_url"] = url
                host = urlsplit(url).hostname
                if host in blocked:
                    attempt["outcome"] = "skipped_host_blocked"
                    attempt["error"] = "prior HTTP 403 or 429; no request made"
                    af.write(
                        json.dumps(attempt, ensure_ascii=False, sort_keys=True) + "\n"
                    )
                    af.flush()
                    done.add(row["id"])
                    print(
                        json.dumps(
                            {
                                "done": len(done),
                                "source": source,
                                "outcome": attempt["outcome"],
                                "bytes": total,
                            }
                        ),
                        flush=True,
                    )
                    continue
                if host in unavailable:
                    raise RuntimeError("robots unavailable: " + unavailable[host])
                delay = 2.2 - (time.monotonic() - last.get(host, 0))
                if delay > 0:
                    time.sleep(delay)
                last[host] = time.monotonic()
                response = gate.fetch(url, transport)
                attempt["status_code"] = response.status_code
                attempt["retrieved_utc"] = datetime.now(UTC).isoformat(
                    timespec="seconds"
                )
                if response.status_code in (403, 429):
                    blocked.add(host)
                if response.status_code != 200:
                    raise RuntimeError("HTTP " + str(response.status_code))
                attempt["m5_body_sha256"] = digest(response.body.encode("utf-8"))
                observations = extract(source, response.body, source_url)
                observations = [
                    o for o in observations if canonical(o["url"]) not in heldout
                ]
                for obs in observations:
                    record = {
                        "id": digest(
                            (
                                row["id"] + "\n" + obs["url"] + "\n" + obs["text"]
                            ).encode()
                        )[:24],
                        "train_example_id": row["id"],
                        "source": source,
                        "source_url": source_url,
                        "request_url": url,
                        "retrieved_utc": attempt["retrieved_utc"],
                        "m5_body_sha256": attempt["m5_body_sha256"],
                        **obs,
                    }
                    ef.write(
                        json.dumps(record, ensure_ascii=False, sort_keys=True) + "\n"
                    )
                ef.flush()
                attempt["records"] = len(observations)
                attempt["outcome"] = (
                    "collected" if observations else "no_usable_material"
                )
            except Exception as exc:
                attempt["outcome"] = "failed"
                attempt["error"] = str(exc)[:300]
            af.write(json.dumps(attempt, ensure_ascii=False, sort_keys=True) + "\n")
            af.flush()
            print(
                json.dumps(
                    {
                        "done": len(done) + 1,
                        "source": source,
                        "outcome": attempt["outcome"],
                        "bytes": total,
                    }
                ),
                flush=True,
            )
            done.add(row["id"])
    verify()


def verify():
    data, hashes, heldout = split_data()
    target_rows = {
        r["id"]: r for r in data["train"] if r.get("origin") == "m9_rule_teacher"
    }
    targets = set(target_rows)
    attempts = rows(OUT / "attempts.jsonl")
    evidence = rows(OUT / "evidence.jsonl")
    if len({a["train_example_id"] for a in attempts}) != len(attempts) or any(
        a["train_example_id"] not in targets for a in attempts
    ):
        raise ValueError("invalid or duplicate attempts")
    if len({e["id"] for e in evidence}) != len(evidence):
        raise ValueError("duplicate evidence IDs")
    by_id = {a["train_example_id"]: a for a in attempts}
    for a in attempts:
        original = json.loads(
            target_rows[a["train_example_id"]]["messages"][1]["content"]
        )["evidence"][0]
        if a["source"] != original["source"] or a["source_url"] != original["url"]:
            raise ValueError("attempt does not match train source")
        if "request_url" in a and a["request_url"] != endpoint(
            a["source"], a["source_url"]
        ):
            raise ValueError("unexpected request URL")
    for e in evidence:
        a = by_id.get(e["train_example_id"])
        if (
            not a
            or a["outcome"] != "collected"
            or any(
                e[k] != a[k]
                for k in (
                    "source",
                    "source_url",
                    "request_url",
                    "retrieved_utc",
                    "m5_body_sha256",
                )
            )
        ):
            raise ValueError("evidence lacks matching successful receipt")
        if any(canonical(e[k]) in heldout for k in ("url", "source_url")):
            raise ValueError("held-out source overlap")
        if (
            e["id"]
            != digest(
                (e["train_example_id"] + "\n" + e["url"] + "\n" + e["text"]).encode()
            )[:24]
        ):
            raise ValueError("evidence ID mismatch")
        p = urlsplit(e["url"])
        expected = {
            "hackernews": "news.ycombinator.com",
            "github": "github.com",
            "yc": "www.ycombinator.com",
        }
        if p.scheme != "https" or p.hostname != expected[e["source"]]:
            raise ValueError("unexpected evidence host")
    for a in attempts:
        if a.get("records", 0) != sum(
            e["train_example_id"] == a["train_example_id"] for e in evidence
        ):
            raise ValueError("receipt count mismatch")
    report = {
        "target_count": len(targets),
        "processed": len(attempts),
        "attempted": sum(a["outcome"] != "skipped_host_blocked" for a in attempts),
        "outcomes": dict(Counter(a["outcome"] for a in attempts)),
        "records": len(evidence),
        "covered_ideas": len({e["train_example_id"] for e in evidence}),
        "records_by_source": dict(Counter(e["source"] for e in evidence)),
        "outcomes_by_source": {
            s: dict(Counter(a["outcome"] for a in attempts if a["source"] == s))
            for s in ("hackernews", "github", "yc")
        },
        "split_sha256": hashes,
        "evidence_sha256": digest((OUT / "evidence.jsonl").read_bytes()),
        "attempts_sha256": digest((OUT / "attempts.jsonl").read_bytes()),
    }
    print(json.dumps(report, indent=2))
    return report


if __name__ == "__main__":
    verify() if sys.argv[1:] == ["--verify"] else main()
