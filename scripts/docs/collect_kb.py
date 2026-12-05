"""Refresh the normalized public metadata snapshot. Offline builds do not run this."""

import hashlib
import json
from datetime import UTC, datetime
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlencode, urlsplit
from urllib.request import Request, urlopen
from urllib.robotparser import RobotFileParser

from services.knowledge.tool_layer import ToolLayer
from services.workflow_providers import safe_text

ROOT = Path(__file__).resolve().parents[2]
DEST = ROOT / "data/kb"
AGENT = "IdeaCardDataset/1.0"
DOMAINS = {"yc-oss.github.io", "hn.algolia.com", "api.github.com"}
TOPICS = ("visualization", "education", "productivity", "music", "calendar",
          "data-visualization", "accessibility", "note-taking")


def transport(url: str) -> tuple[int, str]:
    request = Request(url, headers={"User-Agent": AGENT, "Accept": "application/json"})
    try:
        with urlopen(request, timeout=60) as response:
            return response.status, response.read().decode("utf-8")
    except HTTPError as error:
        return error.code, ""


def collect() -> None:
    policies: dict[str, RobotFileParser] = {}
    gate = ToolLayer(DOMAINS, robots_allowed=lambda u: (
        urlsplit(u).path == "/robots.txt" or policies[urlsplit(u).netloc].can_fetch(AGENT, u)
    ))
    receipts = []
    rows = []
    seen: set[tuple[str, str]] = set()
    seen_titles: set[str] = set()
    for host in sorted(DOMAINS):
        response = gate.fetch(f"https://{host}/robots.txt", transport)
        if response.status_code not in {200, 404}:
            raise RuntimeError(f"robots.txt returned {response.status_code} for {host}")
        policy = RobotFileParser()
        policy.parse(response.body.splitlines())
        policies[host] = policy

    def fetch(url: str):
        response = gate.fetch(url, transport)
        if response.status_code != 200:
            raise RuntimeError(f"{url} returned {response.status_code}")
        receipts.append({
            "url": url, "retrieved_utc": datetime.now(UTC).isoformat(timespec="seconds"),
            "m5_body_sha256": hashlib.sha256(response.body.encode()).hexdigest(),
        })
        return json.loads(response.body)

    def keep(source, key, name, summary, url, tags=(), published=None):
        title = " ".join((name or "").split())
        description = " ".join((summary or "").split())
        if not title or len(description) < 16 or len(description) > 512:
            return
        try:
            safe_text(f"{title}. {description}")
        except ValueError:
            return
        identity = (source, str(key))
        if identity in seen or title.casefold() in seen_titles:
            return
        seen.add(identity)
        seen_titles.add(title.casefold())
        rows.append(dict(source=source, key=str(key), title=title, description=description,
                         url=url, tags=sorted(set(tags)), published=published,
                         request=len(receipts) - 1))

    companies = fetch("https://yc-oss.github.io/api/companies/all.json")
    for company in sorted(companies, key=lambda c: c["id"]):
        keep("yc", company["id"], company["name"], company["one_liner"],
             "https://www.ycombinator.com/companies/" + company["slug"], company["tags"])
        if len(rows) == 500:
            break
    if len(rows) != 500:
        raise ValueError("incomplete YC snapshot")

    for page in range(8):
        params = urlencode(dict(tags="show_hn", hitsPerPage=100, page=page,
                                numericFilters="created_at_i<1704067200"))
        posts = fetch("https://hn.algolia.com/api/v1/search?" + params)
        for post in posts["hits"]:
            title = post.get("title") or ""
            if title.lower().startswith("show hn:"):
                keep("hackernews", post["objectID"], title[8:].strip(), title,
                     "https://news.ycombinator.com/item?id=" + post["objectID"],
                     ["Show HN"], post["created_at"][:10])
            if len(rows) == 1000:
                break
        if len(rows) == 1000:
            break
    if len(rows) != 1000:
        raise ValueError("incomplete HN snapshot")

    for topic in TOPICS:
        params = urlencode(dict(q=f"topic:{topic} archived:false stars:>=20",
                                sort="stars", order="desc", per_page=100))
        repos = fetch("https://api.github.com/search/repositories?" + params)
        for repo in repos["items"]:
            keep("github", repo["id"], repo["full_name"], repo["description"],
                 repo["html_url"], repo["topics"], repo["created_at"][:10])
            if len(rows) == 1500:
                break
        if len(rows) == 1500:
            break
    if len(rows) != 1500:
        raise ValueError("incomplete GitHub snapshot")
    records = "".join(json.dumps(row, sort_keys=True) + "\n" for row in rows).encode()
    manifest = dict(requests=receipts, snapshot_sha256=hashlib.sha256(records).hexdigest())
    (DEST / "snapshot.jsonl").write_bytes(records)
    (DEST / "sources.json").write_bytes((json.dumps(manifest, indent=2) + "\n").encode())


if __name__ == "__main__":
    collect()
