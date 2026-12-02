# Task 10: Dockerfiles & Docker Compose

- **Status:** `NOT STARTED`
- **Schedule:** Day 1 (skeleton) & Day 4 (full images)
- **Assigned Student:** Shahzad Ahmad (`24i-3090`)
- **Responsible Agent:** `devops-engineer`
- **Dependencies:** `T02` (skeleton), `T04`–`T08` (full services)

## Objective
Containerize every module with its own Dockerfile (`>= 6` distinct service images; targeting 1 container per module) and provide a working `docker-compose.yml` for local full-stack execution.

## Requirements
- One Docker image per module (`>= 6` distinct images minimum; target M1 UI, M1 Gateway, M2/Backend, M3 Orchestrator, M4 Scouts, M5 Tool Layer, M6 RAG, M6i Ingestion, M7 Analyst, M8/M9/M12 Agents, M10 Scorer, M11 Verdict Engine, M13 AgenticOps).
- Every service exposes `/health` (liveness) and `/ready` (readiness) and defines a container HEALTHCHECK.
- No secrets, `.env`, or model weights baked into images.
- M1 Frontend reads API URL at runtime via environment variable.

## Implementation Checklist
- [ ] Create slim multi-stage Dockerfiles for each module.
- [ ] Create `docker-compose.yml` wiring Postgres, Redis, and all application modules.
- [ ] Verify clean build and startup (`docker compose up -d` -> all healthy).
- [ ] Document local Docker workflow in `docs/deployment/README.md`.

## Acceptance Criteria
- `docker compose build` succeeds cleanly with `>= 6` distinct service images.
- `docker compose ps` shows all services healthy and core U1–U6 flow works against Compose stack.

## Required Tests
- Container build verification & `/health` + `/ready` smoke probe across every container.

## Expected Deliverables
- Module `Dockerfile`s
- `docker-compose.yml`
- Updated `docs/deployment/README.md`
