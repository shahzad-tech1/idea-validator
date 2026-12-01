---
name: python-backend
description: Conventions, layering, health endpoints, and M11 deterministic Verdict Engine math for M1, M2, and Python microservices.
---

# Python Backend Skill

## Layered Service Structure (M2 & Backend Services)
```text
services/<service>/
  routes/        # FastAPI routers: HTTP auth, Pydantic validation, status codes ONLY
  services/      # Business logic, Redis versioned cache check, orchestration calls
  repositories/  # SQLAlchemy async queries & Redis read/write (no HTTP logic)
  schemas/       # Pydantic v2 request/response DTOs
  main.py        # App factory + /healthz (liveness) + /readyz (readiness)
```

## Mandatory Service Contracts
- **Health probes:** `GET /healthz` returns `{"status": "ok"}` (200); `GET /readyz` verifies Postgres/Redis/upstream connectivity and returns 200 or 503.
- **Validation:** Reject malformed payloads with HTTP 422; enforce M1 rate limits with HTTP 429.
- **Cache key format (M2):** `verdict:{idea_hash}:profile_v{profile_version}:rubric_v{rubric_version}` and return `cache_hit: true|false` in response metadata.

## M11 Verdict Engine Exact Specification (Plain Code, Zero LLM)
1. **Hard Gates (checked first; fail immediately overrides score):**
   - `Evidence`: `>= 3` independent sources on `>= 2` platforms -> else `INSUFFICIENT EVIDENCE`
   - `Feasibility`: estimated effort fits student's `available_hours` -> else `NO-GO` (state hours gap)
   - `Risk`: no legal/safety blocker -> else `NO-GO` (name blocker)
   - `Duplicate`: no same-user core-feature clone unless `Differentiation >= 3.0` -> else `NO-GO` (name product)
2. **Weighted Score (`0..100`):** `sum(weight_i * score_i) / 5.0` (weights sum to 100 from ConfigMap).
3. **Confidence Gate:** `0.7 * mean(dim_confidences) + 0.3 * min(1.0, sources / 5.0)`. If `< 0.5` -> `INSUFFICIENT EVIDENCE`.
4. **Thresholds (`T_go=70`, `T_no=50`, `floor=1.5` on first 5 dims):**
   - `score >= T_go` and all first-5 dims `>= floor` -> `GO`
   - `T_no <= score < T_go` OR any first-5 dim `< floor` -> `PIVOT` (name weakest dimension)
   - `score < T_no` -> `NO-GO`
5. **Challenge:** Each Critic-accepted Skeptic objection lowers matching dim score by `0.5` (cap `-1.0`) and its confidence by `0.1`.
6. **Sensitivity (`BORDERLINE`):** Vary each weight `+/- 20%` (redistribute delta proportionally to other weights) and vary least-confident score `+/- 1.0`; if any run flips verdict -> flag `BORDERLINE` + show flip driver.
7. **Worked Example Assertion (Sec. 5.4):** Portfolio `(15/15/15/25/10/20)` + `(3.5, 2.0, 3.0, 4.0, 3.5, 4.5)` => `70.5 GO`; `-20%` Feasibility weight (`25->20`) => `69.9` (`GO, BORDERLINE`); Competition `2.0->3.0` => `73.5` (stable `GO`).

## Commands & Checklist
- Commands: `ruff check .` | `mypy src/` | `pytest tests/unit -q`
- [ ] Zero SQL or raw HTTP calls in `routes/`
- [ ] Zero LLM calls in M11; rules loaded from external YAML/ConfigMap
- [ ] Cache keys include `profile_version` and `rubric_version`
