# API & Inter-Module Contracts

> Aligned with `Semester_Project_Guide.pdf` Section 3. Names may differ if documented, but every capability must exist.
> Every service exposes `/health` (liveness — process alive) and `/ready` (readiness — dependencies reachable).

## 1. Public Endpoints (M1 Gateway)

| Endpoint | Purpose |
|---|---|
| `POST /auth/register`, `POST /auth/login` | Create account and log in |
| `GET /profile`, `PUT /profile` | Read and update student profile |
| `POST /discover`, `POST /validate` | Start a run; returns a `run_id` |
| `GET /runs/{id}`, `GET /runs/{id}/events` | Status and result; live progress stream (SSE or WebSocket) |
| `POST /runs/{id}/answer`, `POST /approve` | Answer a clarifying question; approve or decline an expensive step |
| `POST /ideas/{id}/challenge`, `POST /ideas/{id}/whatif` | Challenge a claim; apply a change and get a new version |
| `GET /ideas`, `GET /ideas/{id}/versions`, `GET /compare` | History, versions, comparison across 6 dimensions |
| `GET /metrics` | Prometheus-style metrics (or JSON) |

## 2. Internal Endpoints

| Module | Endpoint | Purpose |
|---|---|---|
| M5 | `POST /fetch` | Fetch for a scout — applies allow-list, rate limit, `robots.txt`, cache, sanitizer |
| M6 | `POST /search` | Query with filters; returns ranked evidence items with ids |
| M10 | `POST /score` | In: rubric, idea, evidence. Out: dimension score JSON |
| M11 | `POST /verdict`, `POST /whatif` | In: six scores, profile, config. Out: verdict JSON |
| M12 | `POST /check` | In: claims with evidence ids. Out: supported or not, per claim |
| M13 | `POST /trace`, `GET /runs/{id}/trace` | Write and read trace records |

## 3. Internal Service Contracts (Pydantic / JSON Schema)

Defined once in `shared/schemas/` (or equivalent), validated on every input and output.

| Schema | Key Fields |
|---|---|
| `IdeaCard` | `id`, `name`, `summary`, `problem`, `customer`, `niche_tags`, `stage`, `funding_usd`, `source`, `url`, `published_at`, `fetched_at`, `text` |
| `StudentProfile` | `user_id`, `skills`, `hours_per_week`, `weeks_available`, `team_size`, `compute`, `goal`, `interests` |
| `EvidenceItem` | `evidence_id`, `card_id`, `quote`, `source`, `url`, `retrieved_at` |
| `DimensionScore` | `dimension`, `score` [0..5], `confidence` [0..1], `evidence_ids`, `features`, `reason`, `rubric_version`, `model` |
| `VerdictOutput` | `idea_id`, `version`, `run_id`, `verdict`, `stability`, `score`, `confidence`, `gates`, `weights`, `thresholds`, `scores`, `weakest_dimension`, `what_would_make_go`, `sensitivity`, `versions` |
| `AgentTraceEvent` | `run_id`, `step_id`, `parent_step`, `agent`, `kind`, `tool`, `input`, `output`, `tokens_in`, `tokens_out`, `cost_usd`, `latency_ms`, `retries`, `model`, `cache_hit`, `error`, `ts` |

Full JSON examples are in `docs/database/README.md` Section 3.
