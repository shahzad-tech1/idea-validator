---
name: github-ci-cd
description: GitHub Actions PR validation, Jenkins delivery & nightly AgenticOps evaluation, branch protection, and screenshot evidence workflow.
---

# GitHub CI/CD Skill

## 1. GitHub Actions (`.github/workflows/ci.yml`)
- Trigger: `pull_request` to `dev` and `main`.
- Jobs:
  1. `hygiene-and-configs`: Reject tracked `.env`/weights (`*.safetensors`, `*.bin`, `*.pt`, `*.gguf`), validate JSON/YAML.
  2. `python-checks`: `ruff check .`, `mypy`, `pytest tests/unit tests/contract tests/security`.
  3. `frontend-checks`: `npm ci`, lint, component tests.
  4. `docker-build-check` (Day 4): `docker compose build` or matrix image builds.

## 2. Jenkins Delivery & Nightly Evaluation (`Jenkinsfile`)
- **Delivery Pipeline:** Checkout -> Build module images -> Run unit/contract/integration suite -> Deploy to K8s (`kubectl apply -f k8s/`) -> Wait for `kubectl rollout status` -> Smoke test `/healthz` & `/readyz` (auto-rollback `kubectl rollout undo` on failure).
- **Nightly Cron (`H 2 * * *`):** Run M13 AgenticOps replay evaluation harness + drift report and archive artifacts.

## 3. Required Submission Evidence (Description Sec. 6)
- Screenshot 1: Protected `main` branch settings + PR showing required checks.
- Screenshot 2: Intentional merge-conflict PR resolved cleanly in task branch.
- Screenshot 3: Green GitHub Actions PR run + failing GitHub Actions PR run.
- Screenshot 4: Green Jenkins build + failing Jenkins build.
