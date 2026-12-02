# T12 AgenticOps Report

## Delivered

M13 now provides trace ingestion and retrieval, run summaries, budget pause
decisions with explicit approval, versioned prompt/rubric registration, a
machine-readable dashboard, numeric drift comparison, and a replay evaluation
CLI. Trace events retain step, agent, tool, token, cost, latency, retry, cache,
error, timestamp, and rubric-version fields.

Trace storage uses SQLite and is configurable with `M13_TRACE_DB_PATH`; the
service default is a writable local path and deployments should point it at a
durable volume or migrate the adapter to managed PostgreSQL storage.

## Verification

```bash
python eval/agenticops_eval.py \
  --cases tests/eval/replay_cases.json \
  --output eval/results/agenticops.json
pytest -q tests/unit/test_t12_agenticops.py \
  tests/integration/test_m13_agenticops_api.py \
  tests/eval/test_agenticops_eval.py
```

The dashboard deliberately exposes aggregate operational metrics and recent
run identifiers, not raw trace inputs or outputs. The frontend dashboard uses
the runtime API URL and bearer token through the existing API client.

## Evidence limitation

The local implementation and tests verify deterministic trace, budget,
registry, drift, replay, and dashboard behavior. Live screenshots, nightly
Jenkins execution, M1/M3 trace streaming, and cluster-backed durable storage
require the deployment environment and are not fabricated here.
