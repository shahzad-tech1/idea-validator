---
name: database-design
description: PostgreSQL schema design, Alembic migrations, and versioned Redis caching conventions for M2 and M6.
---

# Database Design Skill

## PostgreSQL (M2 + M6 Metadata)
- Core tables: `users`, `student_profiles` (with `profile_version`), `ideas`, `idea_versions` (storing `profile_version`, `rubric_version`, scores, evidence IDs, verdict), `workflow_runs`, `idea_cards` (source, URL, `content_hash`, `published_at`, niche), `niches`.
- Use versioned migrations (Alembic); never mutate database tables manually in production.
- Add unique constraints on `idea_cards.content_hash` / canonical URL to guarantee idempotent ingestion (M6i).

## Redis Cache Keys
- **Verdicts:** `verdict:{idea_hash}:profile_v{profile_version}:rubric_v{rubric_version}`
- **Retrieval:** `retrieval:{query_hash}:filters_{filter_hash}:kb_v{kb_version}`
- Surface `cache_hit: true|false` in API responses and AgenticOps telemetry.

## Commands
- `alembic revision --autogenerate -m "<msg>"`
- `alembic upgrade head`
- `alembic downgrade -1` (test rollback cleanly)
