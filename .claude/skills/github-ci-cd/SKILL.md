---
name: github-ci-cd
description: Configure GitHub Actions PR validation, Jenkins delivery & nightly evaluation pipelines, and branch protection evidence.
---

# GitHub CI/CD Skill

## GitHub Actions (`.github/workflows/`)
- Trigger on `pull_request` to `dev` and `main`.
- Jobs: Python lint (`ruff`), type check (`mypy`), unit & contract tests (`pytest`), frontend lint/component tests, secret scan, Docker image build check.
- **Evidence needed (Sec. 6):** Screenshot of protected `main` + PR with required checks, green GH Actions run, failing GH Actions run, and resolved merge-conflict PR.

## Jenkins (`Jenkinsfile`)
- Stages: Checkout -> Build Docker images -> Unit/Integration tests -> Deploy to K8s -> Smoke/Health check -> Rollback verification.
- Nightly schedule trigger for AgenticOps replay evaluation & drift check (M13).
- **Evidence needed (Sec. 6):** Screenshot of green Jenkins run and failing Jenkins run.

## Security
- Never hardcode or echo tokens/credentials in workflow YAML or `Jenkinsfile`; use CI secret stores.
