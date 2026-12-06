"""Bounded provider citation check through the in-process M5 FastAPI app."""

from __future__ import annotations

import importlib.util
import json
import os
import sys
from datetime import UTC, datetime
from pathlib import Path

import httpx
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "eval" / "retrieval" / "provider_check.json"
sys.path.insert(0, str(ROOT))


def _m5_client() -> TestClient:
    os.environ["M5_ALLOWED_DOMAINS"] = "hn.algolia.com,api.stackexchange.com"
    module_path = ROOT / "services" / "m5-tool-layer" / "main.py"
    spec = importlib.util.spec_from_file_location("eval_m5_main", module_path)
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load M5 app")
    module = importlib.util.module_from_spec(spec)
    sys.path.insert(0, str(module_path.parent))
    spec.loader.exec_module(module)
    return TestClient(module.app)


def main() -> None:
    report: dict = {
        "timestamp": datetime.now(UTC).isoformat().replace("+00:00", "Z"),
        "allow_list": ["hn.algolia.com", "api.stackexchange.com"],
        "queries_attempted": [], "providers": {
            "hackernews": {"raw_count": 0, "examples": [], "status": "unavailable"},
            "stackoverflow": {"raw_count": 0, "examples": [], "status": "unavailable"},
        },
    }
    try:
        from services.knowledge.collection import collect

        with _m5_client() as m5:
            # One bounded idea query; collection itself uses the project's fixed
            # provider query fan-out and Stack Exchange backoff handling.
            idea = "student learning productivity"
            report["queries_attempted"].append(idea)
            cards, provider_queries = collect(idea, m5, "http://testserver")
            report["provider_queries"] = provider_queries
            for provider in ("hackernews", "stackoverflow"):
                rows = [card for card in cards if card.source == provider]
                report["providers"][provider] = {
                    "raw_count": len(rows),
                    "examples": [card.url for card in rows[:3]],
                    "status": "ok" if rows else "no items returned",
                }
    except (httpx.HTTPError, RuntimeError, ValueError, OSError) as error:
        report["error"] = f"{type(error).__name__}: {error}"
        report["status"] = "unavailable"
    else:
        report["status"] = "ok"
    OUT.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))


if __name__ == "__main__":
    main()
