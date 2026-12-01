# idea-validator

**CS4032 – Software Construction and Development (FAST-NUCES)**
**Project:** Idea Generator with Go / No-Go — An interactive multi-agent system, built and deployed end to end.

> **Current Phase:** Harness initialized (`chore/initial-harness`). Application implementation begins in Day 1 tasks (`tasks/00-index.md`).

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
- [Task Index](file:///D:/SCD_Project/tasks/00-index.md)
- [5-Day Project Plan](file:///D:/SCD_Project/PROJECT_PLAN.md)
- [Requirements Traceability](file:///D:/SCD_Project/docs/REQUIREMENTS_TRACEABILITY.md)
- [Architecture Overview](file:///D:/SCD_Project/docs/architecture/README.md)
- [Contributing & Git Rules](file:///D:/SCD_Project/CONTRIBUTING.md)
