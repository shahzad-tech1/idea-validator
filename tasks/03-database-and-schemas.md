# Task 03: Database Design, Migrations & Versioned Cache

- **Status:** `NOT STARTED`
- **Schedule:** Day 1
- **Assigned Student:** Shahzad Ahmad (`24i-3090`)
- **Responsible Agent:** `data-engineer`
- **Dependencies:** `T02`

## Objective
Implement M2 PostgreSQL schema, Alembic migrations, and versioned Redis caching design for profiles, ideas, versions, workflow runs, and knowledge-base metadata.

## Requirements
- PostgreSQL application tables (M2): `users`, `profiles`, `ideas`, `idea_versions`, `verdicts`, `dimension_scores`, `approvals`, `traces_index`, `conversations`.
- PostgreSQL KB tables (M6/M7): `cards`, `card_sources`, `niches`, `niche_stats`, `ingestion_runs`. Vector store: `chunk_id`, `card_id`, `embedding`, `date`.
- Repeatable forward/backward migrations.
- Redis cache keys MUST include `profile_version` and `rubric_version` (`verdict:{idea_hash}:profile_v{pv}:rubric_v{rv}`), and cache hits MUST be observable.

## Implementation Checklist
- [ ] Write SQLAlchemy models & Alembic initial migration in M2.
- [ ] Implement Redis cache client helper with versioned key builder and `cache_hit` telemetry flag.
- [ ] Document schema & cache keys in `docs/database/README.md`.
- [ ] Provide local Postgres + Redis startup config for Day 1 dev environment.

## Acceptance Criteria
- `alembic upgrade head` and `alembic downgrade -1` succeed cleanly on a fresh Postgres instance.
- Updating `profile_version` or `rubric_version` automatically misses stale cache entries and populates new versioned keys.

## Required Tests
- Migration smoke test (`upgrade` + `downgrade`).
- Redis cache key versioning & hit/miss visibility unit/integration test.

## Expected Deliverables
- M2 DB models & Alembic migrations
- Versioned Redis cache utility
- Updated `docs/database/README.md`
