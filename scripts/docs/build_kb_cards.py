"""Validate the recorded metadata snapshot and produce application cards."""

import hashlib
import json
from collections import Counter
from datetime import datetime
from pathlib import Path
from urllib.parse import urlsplit

from services.knowledge.cards import RawRecord, card_id
from services.shared.schemas import IdeaCard
from services.workflow_providers import public_url, safe_text

ROOT = Path(__file__).resolve().parents[2]
KB = ROOT / "data" / "kb"
HOSTS = {"yc": "www.ycombinator.com", "hackernews": "news.ycombinator.com", "github": "github.com"}
REQUEST_HOSTS = {"yc": "yc-oss.github.io", "hackernews": "hn.algolia.com", "github": "api.github.com"}


def build(snapshot: bytes, manifest: dict) -> bytes:
    if hashlib.sha256(snapshot).hexdigest() != manifest["snapshot_sha256"]:
        raise ValueError("snapshot checksum mismatch")
    requests = manifest["requests"]
    cards = []
    identities = set()
    urls = set()
    counts = Counter()
    for line in snapshot.splitlines():
        row = json.loads(line)
        source = row["source"]
        request = requests[row["request"]]
        if urlsplit(request["url"]).hostname != REQUEST_HOSTS[source]:
            raise ValueError("source request host mismatch")
        if urlsplit(row["url"]).hostname != HOSTS[source]:
            raise ValueError("card URL host mismatch")
        public_url(row["url"])
        text = f'{row["title"]}. {row["description"]}'
        safe_text(text)
        record = RawRecord(source, row["key"], row["url"], row["title"], text)
        identity = card_id(record)
        if identity in identities or row["url"] in urls:
            raise ValueError("duplicate card identity or URL")
        identities.add(identity)
        urls.add(row["url"])
        counts[source] += 1
        fetched = datetime.fromisoformat(request["retrieved_utc"]).date()
        card = IdeaCard(id=identity, name=row["title"], summary=row["description"],
                        problem="", customer="", source=source, url=row["url"],
                        niche_tags=row["tags"], published_at=row["published"],
                        fetched_at=fetched, text=text)
        cards.append(json.dumps(card.model_dump(mode="json"), sort_keys=True, ensure_ascii=True))
    if counts != Counter({"yc": 500, "hackernews": 500, "github": 500}):
        raise ValueError(f"unexpected source counts: {counts}")
    return ("\n".join(cards) + "\n").encode("utf-8")


if __name__ == "__main__":
    data = build((KB / "snapshot.jsonl").read_bytes(), json.loads((KB / "sources.json").read_text(encoding="utf-8")))
    (KB / "cards.jsonl").write_bytes(data)
    print(f"Built {len(data.splitlines())} cards; sha256={hashlib.sha256(data).hexdigest()}")
