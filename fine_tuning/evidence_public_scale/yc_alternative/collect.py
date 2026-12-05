"""Bounded archive of the public YC OSS directory; stops on access restrictions."""

import hashlib
import json
import sys
import time
from datetime import UTC, datetime
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, build_opener
from urllib.robotparser import RobotFileParser

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))
from fine_tuning.evidence_public_scale.collect import AGENT, NoRedirect, split_data
from services.knowledge.tool_layer import ToolLayer

OUT = Path(__file__).resolve().parent
HOST = "yc-oss.github.io"
URL = f"https://{HOST}/api/companies/all.json"
LIMIT = 20_000_000


def main():
    if (OUT / "receipts.json").exists():
        raise ValueError("receipt already exists; refusing to overwrite the archive")
    split_data()  # Abort before network access if frozen splits changed.
    opener = build_opener(NoRedirect)
    policy = RobotFileParser()
    captured = {}

    def transport(url):
        try:
            with opener.open(
                Request(
                    url,
                    headers={
                        "User-Agent": AGENT,
                        "Accept": "application/json, text/plain",
                    },
                ),
                timeout=20,
            ) as resp:
                raw = resp.read(LIMIT + 1)
                if len(raw) > LIMIT:
                    raise ValueError("response exceeds 20 MB limit")
                captured[url] = (raw, dict(resp.headers))
                return resp.status, raw.decode("utf-8")
        except HTTPError as exc:
            return exc.code, ""

    gate = ToolLayer(
        {HOST},
        robots_allowed=lambda url: url.endswith("/robots.txt")
        or policy.can_fetch(AGENT, url),
    )
    receipts = []

    def fetch(url):
        record = {
            "url": url,
            "retrieved_utc": datetime.now(UTC).isoformat(timespec="seconds"),
        }
        try:
            result = gate.fetch(url, transport)
            record["status"] = result.status_code
            if url in captured:
                raw, headers = captured[url]
                sha = hashlib.sha256(raw).hexdigest()
                (OUT / "bodies").mkdir(exist_ok=True)
                (OUT / "bodies" / (sha + ".body")).write_bytes(raw)
                record.update(
                    sha256=sha,
                    bytes=len(raw),
                    headers={
                        k: headers.get(k)
                        for k in ("Content-Type", "ETag", "Last-Modified")
                    },
                )
        except Exception as exc:
            record["error"] = type(exc).__name__ + ": " + str(exc)
        receipts.append(record)
        (OUT / "receipts.json").write_text(
            json.dumps(receipts, indent=2) + "\n", encoding="utf-8"
        )
        return record

    robots = fetch(f"https://{HOST}/robots.txt")
    if robots.get("status") not in (200, 404):
        print(json.dumps(receipts, indent=2))
        return
    policy.parse(
        captured[robots["url"]][0].decode("utf-8").splitlines()
        if robots["status"] == 200
        else []
    )
    time.sleep(2)
    fetch(URL)
    print(json.dumps(receipts, indent=2))


if __name__ == "__main__":
    main()
