# Database & Caching Design

> **Baseline:** Use the Assignment 1 layered pattern (`routes`, `services`, `repositories`) and the schema specifications reconciled from `PDF Project_Guide.pdf` Sections 2–3.

## 1. PostgreSQL Entities (M2)
1. **`users`**: authentication credentials (hashed passwords), account metadata.
2. **`student_profiles`**: `user_id`, `skills`, `hours_per_week`, `weeks_available`, `team_size`, `compute`, `goal` (`startup` | `portfolio` | `course_project`), `profile_version`, `updated_at`.
3. **`ideas`**: submitted or discovered ideas, linked to `user_id` and `niche`.
4. **`idea_versions`**: immutable snapshots per version (`v1`, `v2` from what-if, challenge updates), storing `profile_version`, `rubric_version`, 6 scores, evidence IDs, gate outcomes, and M11 verdict.
5. **`workflow_runs`**: `run_id`, `workflow_type` (`discover` | `validate`), status, budget state, cost, trace summary.
6. **`idea_cards` & `niches`** (M6 / M6i / M7 metadata): deduplicated source URL/hash, source platform, `published_at`, `niche_id`, freshness timestamps, vector index reference.

## 2. Redis Caching Strategy (M2 & M5)
- **Verdict / Validation Cache Key:**
  `verdict:{idea_hash}:profile_v{profile_version}:rubric_v{rubric_version}`
  *(Mandatory per Description Sec. 4: cache keys MUST include profile and rubric versions, and cache hits MUST be visible in UI/telemetry.)*
- **Retrieval Cache Key:**
  `retrieval:{query_hash}:filters_{filter_hash}:kb_v{kb_version}`
- **M5 Tool Layer HTTP Cache:**
  Cached external fetches honoring TTL and `robots.txt` rules.

- **M13 trace storage:**
  Trace events are persisted by the SQLite adapter keyed by `run_id`,
  `step_id`, and timestamp. Production deployments should place the database
  file on durable storage or use a managed database adapter.

## 3. Local development

Start only the database dependencies:

```bash
docker compose -f docker-compose.dev.yml up -d
alembic upgrade head
```

The defaults are development-only credentials. Set `DATABASE_URL` for another
PostgreSQL instance; do not commit credentials or production connection URLs.
To verify the migration is reversible, run `alembic downgrade base` followed by
`alembic upgrade head` against a disposable database.

`services/m2_backend/cache.py` returns `CacheLookup(value, cache_hit)` for every
verdict read. Its key is exactly
`verdict:{idea_hash}:profile_v{profile_version}:rubric_v{rubric_version}`;
changing either version therefore cannot read a stale verdict.
