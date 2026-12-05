"""Collect a bounded set of public source responses; never calls an AI provider."""

import hashlib
import json
import time
from datetime import UTC, datetime
from pathlib import Path
from urllib.error import HTTPError
from urllib.parse import urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
from urllib.robotparser import RobotFileParser

OUT = Path(__file__).resolve().parent / "archive"
AGENT = "SCDProjectEvidenceBot/1.0 (public research; contact project maintainers)"
URLS = [
    "https://api.github.com/repos/pa7/heatmap.js",
    "https://api.github.com/repos/AudioKit/AudioKit",
    "https://hn.algolia.com/api/v1/items/38012032",
    "https://raw.githubusercontent.com/pa7/heatmap.js/master/docs/index.html",
    "https://raw.githubusercontent.com/Leaflet/Leaflet.heat/gh-pages/README.md",
    "https://raw.githubusercontent.com/Leaflet/Leaflet/main/docs/_plugins/heatmaps/heatmap-js.md",
    "https://raw.githubusercontent.com/AudioKit/AudioKit/main/Sources/AudioKit/AudioKit.docc/MigrationGuide.md",
    "https://raw.githubusercontent.com/AudioKit/AudioKit/main/Sources/AudioKit/Internals/Engine/AudioEngine.swift",
    "https://raw.githubusercontent.com/Spencerx/OpenAPI-DevTools/main/README.md",
    "https://raw.githubusercontent.com/agvmdsa/spec-catcher/main/README.md",
]


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None


def main():
    OUT.mkdir(exist_ok=True)
    (OUT / "bodies").mkdir(exist_ok=True)
    opener = build_opener(NoRedirect)
    receipts = []
    policies = {}
    blocked = set()

    def get(url):
        request = Request(url, headers={"User-Agent": AGENT, "Accept": "*/*"})
        try:
            with opener.open(request, timeout=15) as response:
                body = response.read(500001)
                if len(body) > 500000:
                    raise ValueError("response exceeds 500000 bytes")
                return (
                    response.status,
                    body,
                    {
                        k: response.headers.get(k)
                        for k in ("Content-Type", "ETag", "Last-Modified")
                    },
                )
        except HTTPError as exc:
            return exc.code, b"", {}

    for url in URLS:
        host = urlsplit(url).netloc
        receipt = {
            "url": url,
            "retrieved_utc": datetime.now(UTC).isoformat(timespec="seconds"),
        }
        try:
            if host in blocked:
                raise ValueError("host blocked by earlier response")
            if host not in policies:
                status, body, _ = get("https://" + host + "/robots.txt")
                if status not in (200, 404):
                    blocked.add(host)
                    raise ValueError("robots status " + str(status))
                policy = RobotFileParser()
                policy.parse(body.decode("utf-8", "replace").splitlines())
                policies[host] = policy
            if not policies[host].can_fetch(AGENT, url):
                raise ValueError("robots disallows URL")
            time.sleep(1)
            status, body, headers = get(url)
            receipt.update(
                status=status,
                headers=headers,
                retrieved_utc=datetime.now(UTC).isoformat(timespec="seconds"),
            )
            if status in (403, 429):
                blocked.add(host)
            if status == 200:
                sha = hashlib.sha256(body).hexdigest()
                (OUT / "bodies" / (sha + ".body")).write_bytes(body)
                receipt.update(sha256=sha, bytes=len(body))
        except Exception as exc:
            receipt["error"] = str(exc)
        receipts.append(receipt)
        print(json.dumps(receipt), flush=True)
    (OUT / "receipts.json").write_text(
        json.dumps(receipts, indent=2) + "\n", encoding="utf-8"
    )


if __name__ == "__main__":
    main()
