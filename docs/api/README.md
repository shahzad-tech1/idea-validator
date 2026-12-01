# API & Inter-Module Contracts

> **Notice:** Exact endpoint paths and payload field definitions from `Semester_Project_Guide.pdf` (Sections 2 and 3) are **`[TBD: Guide Missing]`**. Do not invent fixed external contract names until verified or finalized in Task 02 / Task 04.

## 1. Planned External Endpoints (M1 Gateway)
- **Health:** `GET /healthz` (liveness), `GET /readyz` (readiness) on every service container.
- **Auth & Profile (U1):** Sign up, log in, get/update student profile (`skills`, `hours`, `team_size`, `compute`, `goal`).
- **Discover (U2, U3):** Start Discover session, stream live agent progress/tool calls/spend, retrieve ranked idea cards.
- **Validate (U5, U6):** Submit idea, answer targeted clarifying questions, retrieve verdict card.
- **Interactive Actions (U4, U7, U8, U9):**
  - Approve/decline over-budget deep search (U4)
  - Ask & apply "what would make this GO?" -> Version 2 (U7)
  - Challenge a claim -> Critic re-evaluation (U8)
  - List history & compare two ideas across 6 dimensions (U9)

## 2. Internal Service Contracts (Pydantic / JSON Schema)
- `StudentProfile` (`skills`, `available_hours`, `team_size`, `compute`, `goal`)
- `IdeaCard` (M6i -> M6: `card_id`, `source`, `url`, `published_at`, `niche`, `problem`, `features`, `complaints`, `content_hash`)
- `DimensionScore` (M9/M10 -> M11: `dimension`, `score` [0..5], `confidence` [0..1], `evidence_ids`, `rationale`, `rubric_version`)
- `VerdictInput` / `VerdictOutput` (M11: hard gate results, weighted score, `verdict`, `borderline`, `sensitivity_flips`, `what_if_suggestions`)
- `AgentTraceEvent` (All -> M13: `run_id`, `module`, `agent`, `tool`, `cost_usd`, `latency_ms`, `rubric_version`, `timestamp`)
