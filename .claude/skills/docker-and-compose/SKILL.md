---
name: docker-and-compose
description: Multi-module containerization (>=6 distinct images), runtime frontend config injection, healthchecks, and local docker-compose.yml.
---

# Docker and Compose Skill

## Target Service Images (One Container per Module)
Ensure at least 6 distinct service images (target full module separation):
1. `m1-ui` (Frontend + runtime `/config.js` entrypoint)
2. `m1-gateway` (API Gateway, auth, rate limit, SSE stream)
3. `m2-backend` (Profile, Idea, Version & Cache service)
4. `m3-orchestrator` (Discover & Validate state machines)
5. `m4-scouts` (Scheduled & on-demand data collection)
6. `m5-tool-layer` (Allow-list, `robots.txt`, sanitizer, sole internet exit)
7. `m6-knowledge-base` (+ `m6i-ingestion` job & `m7-trend-analyst`)
8. `m8-m9-m12-agents` (or separate containers per agent service)
9. `m10-scoring-model` (Fine-tuned 1B–3B LoRA inference + hosted fallback)
10. `m11-verdict-engine` (Stateless deterministic rules service)
11. `m13-agenticops` (Tracing, budgets, eval harness, dashboard)

## Runtime Config Pattern for M1 UI
Never hardcode `localhost:8000` at build time. Use an `entrypoint.sh` generating `/usr/share/nginx/html/config.js` from `M1_API_BASE_URL` at container start.

## Commands & Checklist
- `docker compose build` | `docker compose up -d` | `docker compose ps` | `docker compose logs -f <svc>`
- [ ] Non-root user in Dockerfiles, slim base images, no `.env` or model weights copied into build context
- [ ] Every HTTP service defines `HEALTHCHECK` hitting `/healthz` or `/readyz`
