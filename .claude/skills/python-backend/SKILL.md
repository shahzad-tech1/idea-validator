---
name: python-backend
description: Conventions and checklist for M1 API Gateway, M2 layered services, M11 deterministic Verdict Engine, and Python microservices.
---

# Python Backend Skill

## Architecture Pattern
- **Strict Layering (M2 & Services):** `routes/` (HTTP validation, auth, status codes) -> `services/` (business logic, caching, orchestration) -> `repositories/` (SQLAlchemy/DB queries, Redis access).
- **Schemas:** Use Pydantic v2 models for every request, response, and inter-module payload.
- **Health Endpoints:** Every service exposes `GET /healthz` (liveness) and `GET /readyz` (dependency check: DB/Redis/upstream).

## M11 Verdict Engine Rules
- **Zero LLM calls.** Plain Python reading weights/thresholds (`T_go`, `T_no`, `floor`) from ConfigMap/YAML.
- Check 4 hard gates first -> compute weighted score `(sum(weight * score) / 5)` -> check confidence (`0.7 * mean_conf + 0.3 * min(1, sources/5) >= 0.5`) -> apply thresholds -> run +/-20% sensitivity & +/-1 score perturbation (`BORDERLINE`) -> compute minimal-change what-if.

## Commands
- `ruff check .`
- `mypy src/`
- `pytest -q`

## Checklist
- [ ] No SQL or raw HTTP calls inside `routes/`
- [ ] All config/URLs read from env/ConfigMap
- [ ] Redis cache keys include `profile_version` + `rubric_version`
- [ ] `/healthz` and `/readyz` return HTTP 200 when healthy
