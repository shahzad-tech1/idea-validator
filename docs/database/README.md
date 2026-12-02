# Database & Caching Design

> Schema aligned with `Semester_Project_Guide.pdf` Figure 1 and Section 2.
> Layered backend pattern: `routes -> services -> repositories` (Assignment 1).

## 1. PostgreSQL — Application Data (M2)

| Table | Key Columns |
|---|---|
| `users` | `id`, `email`, `hash`, `created_at` |
| `profiles` | `user_id`, `skills`, `hours`, `team`, `goal` |
| `ideas` | `id`, `user_id`, `title`, `source` (`own` \| `generated`) |
| `idea_versions` | `idea_id`, `version`, `text`, `created_at` |
| `verdicts` | `version_id`, `verdict`, `score`, `confidence` |
| `dimension_scores` | `verdict_id`, `dimension`, `score`, `conf`, `evidence` |
| `approvals` | `run_id`, `action`, `decision` |
| `traces_index` | `run_id`, `cost`, `latency`, `status` |
| `conversations` | `idea_id`, `turns` |

> Redis holds cache entries only — no durable state.

## 2. PostgreSQL — Knowledge Base (M6, M7)

| Table | Key Columns |
|---|---|
| `cards` | `id`, `name`, `one_liner`, `problem`, `customer`, `niche` |
| `card_sources` | `card_id`, `platform`, `url`, `fetched_at` |
| `niches` | `id`, `name`, `size`, `trend_slope` |
| `niche_stats` | `niche_id`, `month`, `launches`, `mentions` |
| `ingestion_runs` | `run_id`, `source`, `added`, `dropped` |

**Vector store** (separate — pgvector or Qdrant): `chunk_id`, `card_id`, `embedding`, `date`

Relationships: cards → niches; chunks → cards; every claim → `card_id`s

## 3. JSON Schemas (Guide Section 2)

### Idea Card (stored in M6)
```json
{
  "id": "card_8f21",
  "name": "ExampleApp",
  "summary": "One line on what it does",
  "problem": "...",
  "customer": "...",
  "niche_tags": ["devtools"],
  "stage": "launched | seed | unknown",
  "funding_usd": 1500000,
  "source": "hackernews",
  "url": "https://...",
  "published_at": "2026-03-02",
  "fetched_at": "2026-11-10",
  "text": "Cleaned text used for embeddings"
}
```

### Student Profile (stored in M2)
```json
{
  "user_id": "u_12",
  "skills": ["python", "react"],
  "hours_per_week": 10,
  "weeks_available": 12,
  "team_size": 2,
  "compute": "laptop | free_gpu | paid",
  "goal": "startup | portfolio | course_project",
  "interests": ["education"]
}
```

### Evidence Item (retrieved from M6)
```json
{
  "evidence_id": "card_8f21#c2",
  "card_id": "card_8f21",
  "quote": "Export is slow",
  "source": "hackernews",
  "url": "https://...",
  "retrieved_at": "..."
}
```

### Dimension Score (from M9 scorer via M10)
```json
{
  "dimension": "demand_pain",
  "score": 3.5,
  "confidence": 0.7,
  "evidence_ids": ["card_8f21#c2", "card_77a1#c0"],
  "features": { "n_sources": 4, "trend_growth": 0.31 },
  "reason": "Short explanation citing the ids above",
  "rubric_version": "demand_pain@v3",
  "model": "scorer-lora@v2"
}
```

### Verdict (from M11)
```json
{
  "idea_id": "idea_5",
  "version": 2,
  "run_id": "run_90",
  "verdict": "GO | PIVOT | NO-GO | INSUFFICIENT_EVIDENCE",
  "stability": "STABLE | BORDERLINE",
  "score": 70.5,
  "confidence": 0.74,
  "gates": { "evidence": "pass", "feasibility": "pass", "risk": "pass", "duplicate": "pass" },
  "weights": { "demand_pain": 15, "competition": 15, "differentiation": 15, "feasibility": 25, "risk": 10, "learning": 20 },
  "thresholds": { "T_go": 70, "T_no": 50, "floor": 1.5 },
  "scores": [],
  "weakest_dimension": "competition",
  "what_would_make_go": [{ "change": "Narrow to X segment", "new_score": 73.5, "new_verdict": "GO" }],
  "sensitivity": { "runs": 14, "flipped": 3 },
  "versions": { "engine": "m11@v1", "rubrics": "r5", "profile_weights": "w2" }
}
```

### Trace Record (written to M13 for every step)
```json
{
  "run_id": "run_90",
  "step_id": 12,
  "parent_step": 9,
  "agent": "competition_scorer",
  "kind": "tool_call | llm_call | decision",
  "tool": "search_kb",
  "input": "...",
  "output": "...",
  "tokens_in": 812,
  "tokens_out": 140,
  "cost_usd": 0.0004,
  "latency_ms": 930,
  "retries": 0,
  "model": "scorer-lora@v2",
  "cache_hit": false,
  "error": null,
  "ts": "..."
}
```

## 4. Redis Caching Strategy (M2 & M5)

- **Verdict / Validation Cache Key:**
  `verdict:{idea_hash}:profile_v{profile_version}:rubric_v{rubric_version}`
  *(MUST include both versions; cache hits MUST be visible in UI/telemetry)*
- **Retrieval Cache Key:**
  `retrieval:{query_hash}:filters_{filter_hash}:kb_v{kb_version}`
- **M5 Tool Layer HTTP Cache:** Cached external fetches honouring TTL and `robots.txt`

## 5. Files on Volumes (M13 & M10t)
- `traces/*.jsonl` — one JSON line per trace record
- `prompts/` and `rubrics/` — versioned in git
- `eval/results/*.json` — evaluation run outputs
