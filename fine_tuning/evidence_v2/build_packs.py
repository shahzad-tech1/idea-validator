"""Build richer, unlabelled evidence packs for M10 scorer training ideas.

Each training idea in the source dataset carries one short listing. This script
adds public evidence aimed at the rubric checks (user reports, alternatives,
licence and stack) and writes NEW files only; the source splits are not changed.
No model or labelling API is called.

All requests go through the M5 ToolLayer (host allow-list, robots.txt, per-host
rate limit, instruction sanitising) with pacing and a body-size cap. GitHub is
used unauthenticated on purpose: committed scripts must not read tokens.

    python -m fine_tuning.evidence_v2.build_packs --per-source 4 --output-dir fine_tuning/evidence_v2/pilot
    python -m fine_tuning.evidence_v2.build_packs --offline-only ...   # knowledge-base alternatives only
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
import time
from collections.abc import Callable
from datetime import UTC, datetime
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote_plus, urlsplit
from urllib.request import Request, urlopen
from urllib.robotparser import RobotFileParser

from services.knowledge.tool_layer import ToolLayer
from services.shared.schemas import EvidenceItem

ROOT = Path(__file__).resolve().parents[2]
SOURCE = ROOT / "fine_tuning/data/t06-scorer-300-evidence"
KB_CARDS = ROOT / "data/kb/cards.jsonl"
AGENT = "IdeaCardDataset/1.0"
HOSTS = {"api.github.com", "raw.githubusercontent.com", "hn.algolia.com"}
PACE_SECONDS = {
    "api.github.com": 2.0,
    "raw.githubusercontent.com": 1.0,
    "hn.algolia.com": 1.0,
}
MAX_BODY = 1_000_000
QUOTE_LIMIT = 700
README_LIMIT = 1200
STOP = set(
    "a an and the of for to in on with by from at as is are be this that it its your you our "
    "prototype alternative use case show hn app tool tools library open source based simple "
    "new using build built make way better look like free get all one more just about what".split()
)

Transport = Callable[[str], tuple[int, str]]


def digest(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def clean(text: str, limit: int = QUOTE_LIMIT) -> str:
    """Strip HTML and markdown noise, collapse whitespace and cap length."""
    text = html.unescape(re.sub(r"<[^>]+>", " ", text or ""))
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", " ", text)  # images and badges
    text = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", text)  # keep link text
    text = re.sub(r"\s+", " ", text).strip()
    return text[:limit].rstrip()


def tokens(text: str) -> set[str]:
    return {
        t
        for t in re.findall(r"[a-z0-9][a-z0-9+#.-]{2,}", text.lower())
        if t not in STOP
    }


def evidence(
    kind: str,
    card_id: str,
    quote: str,
    source: str,
    platform: str,
    url: str,
    retrieved_at: str,
    published_at: str | None = None,
) -> dict:
    item = {
        "card_id": card_id,
        "evidence_id": f"{kind}:{digest(url + '|' + quote)[:16]}",
        "platform": platform,
        "quote": quote,
        "retrieved_at": retrieved_at,
        "source": source,
        "url": url,
    }
    if published_at:
        item["published_at"] = published_at[:10]
    EvidenceItem.model_validate(item)
    return item


class Fetcher:
    """Paced, receipt-keeping access through the M5 ToolLayer."""

    def __init__(
        self,
        transport: Transport | None = None,
        robots: Callable[[str], bool] | None = None,
    ):
        self._policies: dict[str, RobotFileParser] = {}
        self.gate = ToolLayer(
            HOSTS,
            max_requests_per_domain=30,
            window_seconds=60,
            robots_allowed=robots or self._robots_allowed,
        )
        self.transport = transport or self._http
        self.receipts: list[dict] = []
        self._last: dict[str, float] = {}
        self.blocked: set[str] = set()

    def _robots_allowed(self, url: str) -> bool:
        host = urlsplit(url).hostname or ""
        if host not in self._policies:
            policy = RobotFileParser(f"https://{host}/robots.txt")
            policy.read()  # a missing robots.txt (404) allows all
            self._policies[host] = policy
        return self._policies[host].can_fetch(AGENT, url)

    @staticmethod
    def _http(url: str) -> tuple[int, str]:
        accept = (
            "application/vnd.github.raw" if "/readme" in url else "application/json"
        )
        try:
            with urlopen(
                Request(url, headers={"User-Agent": AGENT, "Accept": accept}),
                timeout=20,
            ) as response:
                return response.status, response.read(MAX_BODY + 1).decode(
                    "utf-8", "replace"
                )
        except HTTPError as error:
            return error.code, ""
        except URLError:
            return 0, ""

    def get(self, url: str) -> str | None:
        host = urlsplit(url).hostname or ""
        if host in self.blocked:
            self.receipts.append({"url": url, "status": "skipped-host-blocked"})
            return None
        wait = PACE_SECONDS.get(host, 1.0) - (
            time.monotonic() - self._last.get(host, 0.0)
        )
        if wait > 0:
            time.sleep(wait)
        self._last[host] = time.monotonic()
        response = self.gate.fetch(url, self.transport)
        body = response.body
        receipt = {
            "url": url,
            "status": response.status_code,
            "retrieved_at": datetime.now(UTC).isoformat(timespec="seconds"),
            "body_sha256": digest(body) if body else None,
        }
        self.receipts.append(receipt)
        if response.status_code in (403, 429):
            self.blocked.add(host)  # stop hitting a host that refused us
        if response.status_code != 200 or len(body) > MAX_BODY:
            return None
        return body

    def json(self, url: str):
        body = self.get(url)
        return json.loads(body) if body else None


def kb_alternatives(
    target_card: str, idea_text: str, cards: list[dict], limit: int = 3
) -> list[dict]:
    """Offline: knowledge-base cards that look like alternatives (shared terms and tags)."""
    wanted = tokens(idea_text)
    counts: dict[str, int] = {}
    for card in cards:
        for tag in {t.lower() for t in card.get("niche_tags", [])}:
            counts[tag] = counts.get(tag, 0) + 1
    common = {
        tag for tag, n in counts.items() if n > len(cards) * 0.03
    }  # e.g. "show hn" is on every HN card
    target = next((c for c in cards if c["id"] == target_card), None)
    tags = {t.lower() for t in (target or {}).get("niche_tags", [])} - common
    scored = []
    for card in cards:
        if card["id"] == target_card:
            continue
        shared_words = len(wanted & tokens(card.get("text", "")))
        shared_tags = len(tags & {t.lower() for t in card.get("niche_tags", [])})
        if shared_words >= 1 and shared_words + 2 * shared_tags >= 2:
            scored.append((shared_words + 2 * shared_tags, card["id"], card))
    scored.sort(key=lambda item: (-item[0], item[1]))
    return [card for _, _, card in scored[:limit]]


def github_slug(url: str) -> str | None:
    match = re.match(r"https://github\.com/([^/]+/[^/#?]+)", url)
    return match.group(1) if match else None


def hn_id(url: str) -> str | None:
    match = re.search(r"item\?id=(\d+)", url)
    return match.group(1) if match else None


def github_evidence(fetch: Fetcher, slug: str, card_id: str) -> list[dict]:
    items: list[dict] = []
    readme = fetch.get(f"https://raw.githubusercontent.com/{slug}/HEAD/README.md")
    if readme:
        quote = clean(readme, README_LIMIT)
        if quote:
            items.append(
                evidence(
                    "readme",
                    card_id,
                    quote,
                    "github",
                    "github-readme",
                    f"https://github.com/{slug}#readme",
                    now(),
                )
            )
    meta = fetch.json(f"https://api.github.com/repos/{slug}")
    if meta:
        licence = (meta.get("license") or {}).get("spdx_id") or "none stated"
        quote = (
            f"Repository metadata (GitHub API, not a quotation): licence {licence}; "
            f"primary language {meta.get('language') or 'unknown'}; {meta.get('stargazers_count', 0)} stars; "
            f"{meta.get('open_issues_count', 0)} open issues and pull requests; archived {bool(meta.get('archived'))}; "
            f"last push {str(meta.get('pushed_at') or 'unknown')[:10]}; topics: {', '.join(meta.get('topics') or []) or 'none'}."
        )
        items.append(
            evidence(
                "ghmeta",
                card_id,
                quote,
                "github",
                "github-api",
                f"https://github.com/{slug}",
                now(),
                meta.get("created_at"),
            )
        )
    issues = fetch.json(
        f"https://api.github.com/repos/{slug}/issues?state=all&sort=comments&direction=desc&per_page=10"
    )
    for issue in [i for i in (issues or []) if "pull_request" not in i][:3]:
        quote = clean(f"{issue.get('title', '')}. {issue.get('body') or ''}")
        if quote:
            items.append(
                evidence(
                    "issue",
                    card_id,
                    quote,
                    "github",
                    "github-issue",
                    issue["html_url"],
                    now(),
                    issue.get("created_at"),
                )
            )
    return items


def hn_comment_items(
    hits: list[dict], card_id: str, limit: int, kind: str
) -> list[dict]:
    items = []
    for hit in hits:
        text = clean(hit.get("text") or hit.get("comment_text") or "")
        if len(text) < 80:  # skip one-liners that cannot support a check
            continue
        identifier = hit.get("id") or hit.get("objectID")
        items.append(
            evidence(
                kind,
                card_id,
                text,
                "hackernews",
                "hackernews-comment",
                f"https://news.ycombinator.com/item?id={identifier}",
                now(),
                hit.get("created_at"),
            )
        )
        if len(items) >= limit:
            break
    return items


def hn_thread_evidence(fetch: Fetcher, item_id: str, card_id: str) -> list[dict]:
    thread = fetch.json(f"https://hn.algolia.com/api/v1/items/{item_id}")
    if not thread:
        return []
    items = []
    if clean(thread.get("text") or ""):
        items.append(
            evidence(
                "hnpost",
                card_id,
                clean(thread["text"]),
                "hackernews",
                "hackernews-post",
                f"https://news.ycombinator.com/item?id={item_id}",
                now(),
                thread.get("created_at"),
            )
        )
    children = sorted(
        thread.get("children") or [], key=lambda c: -len(c.get("text") or "")
    )
    return items + hn_comment_items(children, card_id, 5, "hncomment")


JOB_POST = re.compile(
    r"\b(full[- ]?time|part[- ]?time|onsite|on-site|remote|hiring|visa|relocation|salary)\b",
    re.I,
)


def is_job_post(text: str) -> bool:
    """'Who is hiring' entries: pipe-separated headers plus job words."""
    return text.count("|") >= 2 and bool(JOB_POST.search(text))


def mentions_name(name: str, text: str) -> bool:
    """Case-sensitive whole-word match of the full name, so 'Everyday.me' is not 'everyday'."""
    return (
        re.search(rf"(?<![\w.]){re.escape(name)}(?![\w])", clean(text, 100_000))
        is not None
    )


def hn_mentions(fetch: Fetcher, name: str, card_id: str, limit: int = 3) -> list[dict]:
    if len(name) < 4:
        return []
    found = fetch.json(
        f"https://hn.algolia.com/api/v1/search?query={quote_plus(chr(34) + name + chr(34))}&tags=comment&hitsPerPage=30"
    )
    hits = [
        h
        for h in (found or {}).get("hits", [])
        if mentions_name(name, h.get("comment_text") or "")
        and not is_job_post(h.get("comment_text") or "")
    ]
    return hn_comment_items(hits, card_id, limit, "hnmention")


def now() -> str:
    return datetime.now(UTC).isoformat(timespec="seconds")


def build_pack(row: dict, cards: list[dict], fetch: Fetcher | None) -> dict:
    payload = json.loads(row["messages"][1]["content"])
    original = payload["evidence"][0]
    items = list(payload["evidence"])
    if fetch is not None:
        if original["source"] == "github" and (slug := github_slug(original["url"])):
            items += github_evidence(fetch, slug, original["card_id"])
            items += hn_mentions(fetch, slug.split("/")[1], original["card_id"])
        elif original["source"] == "hackernews" and (item_id := hn_id(original["url"])):
            items += hn_thread_evidence(fetch, item_id, original["card_id"])
        elif original["source"] == "yc":
            card = next((c for c in cards if c["id"] == original["card_id"]), None)
            name = (card or {}).get("name") or original["quote"].split(". ")[0].strip()
            items += hn_mentions(fetch, name, original["card_id"], limit=5)
    for card in kb_alternatives(original["card_id"], payload["idea"]["text"], cards):
        items.append(
            evidence(
                "kbalt",
                card["id"],
                clean(card["text"]),
                card["source"],
                card["source"],
                card["url"],
                card.get("fetched_at", "2026-12-03") + "T00:00:00Z",
                card.get("published_at"),
            )
        )
    seen, unique = set(), []
    for item in items:
        if item["evidence_id"] not in seen:
            seen.add(item["evidence_id"])
            unique.append(item)
    return {
        "train_example_id": row["id"],
        "original_content_sha256": row["content_sha256"],
        "input": {**payload, "evidence": unique},
    }


def select_rows(source: Path, per_source: int) -> list[dict]:
    rows = [
        json.loads(line)
        for line in (source / "train.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    chosen, counts = [], {}
    for row in sorted(
        (r for r in rows if r.get("origin") == "m9_rule_teacher"), key=lambda r: r["id"]
    ):
        kind = json.loads(row["messages"][1]["content"])["evidence"][0]["source"]
        if counts.get(kind, 0) < per_source:
            counts[kind] = counts.get(kind, 0) + 1
            chosen.append(row)
    return chosen


def summarise(packs: list[dict]) -> dict:
    per_kind: dict[str, int] = {}
    sizes = []
    for pack in packs:
        evidence_list = pack["input"]["evidence"]
        sizes.append(len(evidence_list))
        for item in evidence_list:
            kind = (
                item["evidence_id"].split(":")[0]
                if ":" in item["evidence_id"]
                else "original"
            )
            per_kind[kind] = per_kind.get(kind, 0) + 1
    return {
        "packs": len(packs),
        "evidence_items_per_pack": sizes,
        "items_by_kind": per_kind,
    }


def write_jsonl(path: Path, rows: list[dict]) -> None:
    text = "".join(
        json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n" for row in rows
    )
    path.write_text(text, encoding="utf-8", newline="\n")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--source", type=Path, default=SOURCE)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument(
        "--per-source",
        type=int,
        default=4,
        help="ideas per source type (github, hackernews, yc)",
    )
    parser.add_argument(
        "--offline-only",
        action="store_true",
        help="add knowledge-base alternatives only",
    )
    parser.add_argument(
        "--github-api-pace",
        type=float,
        default=PACE_SECONDS["api.github.com"],
        help="seconds between GitHub API calls; 61 stays under the unauthenticated 60/hour",
    )
    args = parser.parse_args()
    PACE_SECONDS["api.github.com"] = args.github_api_pace
    if args.output_dir.exists() and any(args.output_dir.iterdir()):
        raise SystemExit(f"{args.output_dir} is not empty; choose a new folder")
    args.output_dir.mkdir(parents=True, exist_ok=True)
    cards = [
        json.loads(line)
        for line in KB_CARDS.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    fetch = None if args.offline_only else Fetcher()
    packs = [
        build_pack(row, cards, fetch)
        for row in select_rows(args.source, args.per_source)
    ]
    write_jsonl(args.output_dir / "packs.jsonl", packs)
    write_jsonl(args.output_dir / "receipts.jsonl", fetch.receipts if fetch else [])
    summary = summarise(packs) | {
        "source_dir": str(args.source.relative_to(ROOT))
        if args.source.is_relative_to(ROOT)
        else str(args.source),
        "blocked_hosts": sorted(fetch.blocked) if fetch else [],
        "created_at": now(),
    }
    (args.output_dir / "summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
