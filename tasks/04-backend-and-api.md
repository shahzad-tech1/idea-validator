# Task 04: Backend Services & M1 API Gateway

- **Status:** `NOT STARTED`
- **Schedule:** Day 1–2
- **Assigned Student:** Muhammad Ali (`24i-3158`)
- **Responsible Agent:** `backend-developer`
- **Dependencies:** `T02`, `T03`

## Objective
Build the M1 API Gateway (sole entrance) and M2 layered backend (`routes -> services -> repositories`) supporting auth, profile CRUD, Discover/Validate dispatch, live progress streaming, budget approval, Challenge, What-If v2, and history/comparison.

## Requirements
- M1 Gateway: login/signup, rate limiting, Pydantic input validation, live progress streaming (SSE/WebSocket), `/health` and `/ready`.
- M2 Layered Backend: strict `routes -> services -> repositories` architecture (Assignment 1 pattern).
- Endpoints (Guide Sec. 3): `POST /auth/register`, `POST /auth/login`, `GET/PUT /profile`, `POST /discover`, `POST /validate`, `GET /runs/{id}`, `GET /runs/{id}/events`, `POST /runs/{id}/answer`, `POST /approve`, `POST /ideas/{id}/challenge`, `POST /ideas/{id}/whatif`, `GET /ideas`, `GET /ideas/{id}/versions`, `GET /compare`, `GET /metrics`.

## Implementation Checklist
- [ ] Scaffold M1 API Gateway & M2 backend service with `/health` and `/ready`.
- [ ] Implement auth (hashed passwords + JWT/session) and profile CRUD (bumping `profile_version` on edit).
- [ ] Implement rate limiter & strict request validation on M1 Gateway.
- [ ] Implement Discover/Validate trigger, SSE/WS progress stream, budget approval endpoint, Challenge, What-If v2, and Idea Comparison endpoints.
- [ ] Update `docs/api/README.md` with finalized routes and OpenAPI examples.

## Acceptance Criteria
- All endpoints validate invalid payloads with structured 4xx errors.
- Profile updates increment `profile_version` and invalidate/bypass old cached verdicts.
- Rate limit returns HTTP 429 when exceeded.

## Required Tests
- Repository & service layer unit tests (mocked and real DB).
- API Gateway auth, validation, rate-limit, and cache-hit visibility integration tests.

## Expected Deliverables
- M1 API Gateway service
- M2 layered backend service (`routes/`, `services/`, `repositories/`)
- Updated `docs/api/README.md`
