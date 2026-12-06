"""One actual HTTP inference using existing offline weights; no training or paid API."""

import hashlib
import json
import time
from pathlib import Path

import httpx

root = Path(__file__).resolve().parents[1]
frozen = json.loads(
    (root / "docs/reports/retrieval/six-idea-results.json").read_text(encoding="utf-8")
)
case = next(row for row in frozen if row["case"] == "passwords")
evidence = [
    {k: v for k, v in row.items() if k != "semantic_similarity"}
    for row in case["completed"]["results"]
]
payload = {"rubric": "rubric-v1", "idea": {"text": case["query"]}, "evidence": evidence}
started = time.monotonic()
response = httpx.post("http://127.0.0.1:18110/score", json=payload, timeout=180)
record = {
    "endpoint": "http://127.0.0.1:18110/score",
    "http_status": response.status_code,
    "latency_seconds": time.monotonic() - started,
    "request": payload,
    "response": response.json(),
    "adapter_sha256": hashlib.sha256(
        Path(
            "D:/SCD_Project/models/artifacts/provisional-qlora-20261205/adapter/adapter_model.safetensors"
        ).read_bytes()
    ).hexdigest(),
    "scope": "Actual offline adapter inference over HTTP; this is not a numeric-quality evaluation.",
}
(root / "docs/submission/final/live-m10-verification.json").write_text(
    json.dumps(record, indent=2), encoding="utf-8"
)
scores = record["response"].get("scores", [])
print(
    {
        "http_status": response.status_code,
        "dimensions": len(scores),
        "positive_confidence_dimensions": sum(
            row.get("confidence", 0) > 0 for row in scores
        ),
        "latency_seconds": round(record["latency_seconds"], 2),
    }
)
