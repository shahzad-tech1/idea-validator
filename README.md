# idea-validator

## Current submission continuation

The evidence-backed Word/PDF report, authentic screenshots, test results and
mandatory-requirement reconciliation are in `docs/submission/final/`.
See `FINAL_STATUS.md` there for current verified results and unresolved security,
model-label and protected-review gates; older task checkboxes are historical.
Local reproduction is documented in `INSTALLATION_AND_DEMO.md`.

**CS4032 – Software Construction and Development (FAST-NUCES)**
**Project:** Idea Generator with Go / No-Go — An interactive multi-agent system, built and deployed end to end.

> **Current Phase:** The feature chain is integrated on `integrate/t06-dev` for PR into `dev`. Local Python/frontend checks pass; Docker/Kubernetes execution and external hosted evidence remain environment-dependent and are reported honestly in the integration reports.

## Team
| Student | Roll Number | Primary Focus |
|---|---|---|
| Muhammad Ali | 24i-3158 | Project Lead, Architecture, Backend/Gateway, Orchestrator, Agents, Verdict Engine, AgenticOps, CI/CD Coordination |
| Shahzad Ahmad | 24i-3090 | Frontend/Dashboard, PostgreSQL & Redis, Knowledge Base & Ingestion, Scouts & Tool Layer, Scoring Service, Docker & Kubernetes |

## System Overview (Modules M1–M14)
- **M1** Web UI & API Gateway | **M2** Profile, Session & Cache (Postgres + Redis) | **M3** Orchestrator
- **M4** Scout Agents | **M5** Tool Layer (sole internet exit via `NetworkPolicy`) | **M6 / M6i** Knowledge Base (RAG) & Ingestion
- **M7** Niche & Trend Analyst | **M8** Idea Generator Agents | **M9** Validation Scorers
- **M10 / M10t** Fine-Tuned Scoring Model & Offline Pipeline | **M11** Deterministic Verdict Engine
- **M12** Critic & Guardrails | **M13** AgenticOps | **M14** Platform (GitHub Actions, Jenkins, Docker, K8s)

## Repository Structure
- `CLAUDE.md` — Project-wide instructions for AI coding agents and developers
- `PROJECT_PLAN.md` — 5-day execution schedule, critical path, and ownership matrix
- `CONTRIBUTING.md` — Git workflow, branching, PRs, Conventional Commits, merge-conflict exercise
- `.claude/` — Claude Code settings, specialized agents, reusable skills, and mandatory rules
- `tasks/` — Task specifications (`00-index.md` to `15-final-integration.md`)
- `docs/` — Traceability matrix, architecture, ADRs, API/DB/deployment docs, AI usage & contribution logs
- `.github/` — PR/issue templates, `CODEOWNERS`, branch protection checklist, workflow docs

## Quick Links
- [Task Index](tasks/00-index.md)
- [5-Day Project Plan](PROJECT_PLAN.md)
- [Requirements Traceability](docs/REQUIREMENTS_TRACEABILITY.md)
- [Architecture Overview](docs/architecture/README.md)
- [Contributing & Git Rules](CONTRIBUTING.md)

## Local quickstart

Python checks use the repository requirements and run without external network
access after installation:

```bash
python -m pip install -r requirements.txt
pytest -q
python eval/retrieval_gate.py --cases eval/retrieval_cases.jsonl --min-recall-at-k 0.80 --min-citation-rate 0.95
python eval/agenticops_eval.py --cases tests/eval/replay_cases.json
```

Frontend checks:

```bash
cd frontend
npm ci
npm test -- --run
npm run lint
npm run typecheck
npm run build
```

Container and Kubernetes configuration validation:

```bash
docker compose -f docker-compose.yml config --quiet
kubeconform -strict -summary k8s/*.yaml
kubectl apply --dry-run=client --validate=strict -f k8s/
```

The Docker daemon, Kubernetes cluster, hosted Jenkins/GitHub evidence, branch
protection administration, and real external screenshot capture are
environment-dependent. The reports mark those items explicitly instead of
claiming local tests prove them.

## Submission evidence

- [Documentation and report index](docs/reports/README.md)
- [T09 testing report](docs/reports/T09_TEST_REPORT.md)
- [T11 Kubernetes report](docs/reports/T11_KUBERNETES_REPORT.md)
- [T12 AgenticOps report](docs/reports/T12_AGENTICOPS_REPORT.md)
- [T13 CI/CD report](docs/reports/T13_CICD_REPORT.md)
- [T15 final integration report](docs/reports/T15_FINAL_INTEGRATION.md)
- [Contribution table](docs/CONTRIBUTIONS.md)
- [AI usage log](docs/AI_USAGE_LOG.md)
