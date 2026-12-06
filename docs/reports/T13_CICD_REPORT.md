# T13 CI/CD Report

## Delivered

GitHub Actions now covers secret scanning, Ruff, Mypy, unit and contract tests,
integration/security/evaluation/E2E tests, retrieval quality, Docker build and
Trivy scanning, Compose topology, Kubernetes manifest validation, frontend
checks, and AgenticOps evaluation artifacts.

Jenkins runs validation, builds/scans images, pushes only with configured
registry credentials, deploys SHA-tagged images to Kubernetes on `dev`/`main`,
smoke-tests the gateway, supports per-deployment rollback, and archives the
nightly retrieval/verdict/AgenticOps reports.

## Local checks

```bash
pytest -q
python eval/retrieval_gate.py --cases eval/retrieval_cases.jsonl --min-recall-at-k 0.80 --min-citation-rate 0.95
python eval/agenticops_eval.py --cases tests/eval/replay_cases.json
docker compose -f docker-compose.yml config --quiet
```

## External evidence boundary

Branch protection, hosted green/failing GitHub runs, Jenkins execution,
registry pushes, Kubernetes rollout/rollback, NetworkPolicy enforcement, and
the intentional merge-conflict PR require external credentials and services.
The repository includes fail-closed verification scripts and documentation,
but no screenshots or hosted-run claims are fabricated locally.
