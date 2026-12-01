---
name: docker-and-compose
description: Build one container image per module (>= 6 distinct images) and orchestrate local dev stack via docker-compose.yml.
---

# Docker and Compose Skill

## Rules
- **One Image per Module:** Keep Dockerfiles slim (multi-stage builds where applicable), non-root user, no `.env` or secrets baked into layers.
- **Distinct Images:** At least 6 distinct service images (targeting full module separation across M1–M13 + M6i).
- **Healthchecks:** Every service defines `/healthz` / `/readyz` and a `HEALTHCHECK` or Compose `healthcheck`.
- **Runtime Config:** Inject `M1_API_BASE_URL` and DB/Redis URLs at runtime via environment variables / ConfigMaps.

## Commands
- `docker compose build`
- `docker compose up -d`
- `docker compose ps`
- `docker compose logs -f <service>`
- `docker compose down`
