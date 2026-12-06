"""Live M6/M13 verification inside the existing Docker network; no labels inferred."""
import json
import subprocess
import time
from pathlib import Path

CASES = [
    ("student_team", "What opportunities exist for helping university students find compatible teammates for course projects?"),
    ("passwords", "A self hosted password manager for small business teams"),
    ("solar", "Solar panel fault detection for commercial rooftop installations"),
    ("health", "Remote blood glucose monitoring for patients with diabetes"),
    ("ambiguous", "A bank fraud detection service for credit card transactions"),
    ("unsupported", "Quantum whale translation for underwater lawyers"),
]
out = Path(__file__).resolve().parents[1] / "docs/submission/final"
results = []
for name, query in CASES:
    code = "import httpx,json,sys; r=httpx.post('http://127.0.0.1:8005/search',json=json.loads(sys.argv[1]),timeout=90);r.raise_for_status();print(r.text)"
    started = time.monotonic()
    try:
        response = subprocess.run(["docker", "exec", "scd-local-demo-m6-knowledge-base-1", "python", "-c", code, json.dumps({"query": query, "top_k": 10})], capture_output=True, text=True, timeout=100, check=True)
        results.append({"case": name, "query": query, "response": json.loads(response.stdout), "latency_seconds": time.monotonic()-started, "assessment": "unlabeled; do not transfer prior review labels"})
        print(name, "returned", len(results[-1]["response"]["results"]), flush=True)
    except (subprocess.SubprocessError, json.JSONDecodeError) as error:
        results.append({"case": name, "query": query, "error_type": type(error).__name__, "latency_seconds": time.monotonic()-started})
        print(name, "failed", type(error).__name__, flush=True)
    (out / "live-six-domain-observations.json").write_text(json.dumps(results, indent=2), encoding="utf-8")

response = subprocess.run(["docker", "exec", "scd-local-demo-m13-agenticops-1", "python", "-c", "import httpx,json;d=httpx.get('http://127.0.0.1:8013/dashboard').json();r=d.get('recent_runs',[]);print(json.dumps({'dashboard':d,'sample_trace':httpx.get('http://127.0.0.1:8013/runs/'+r[-1]+'/trace').json() if r else None}))"],capture_output=True,text=True,timeout=15,check=True)
(out / "live-agenticops-observation.json").write_text(response.stdout,encoding="utf-8")
