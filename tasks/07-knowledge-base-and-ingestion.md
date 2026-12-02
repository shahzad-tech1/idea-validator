# Task 07: Tool Layer, Scouts, Knowledge Base (RAG) & Niche Analyst

- **Status:** `NOT STARTED`
- **Schedule:** Day 2
- **Assigned Student:** Shahzad Ahmad (`24i-3090`)
- **Responsible Agent:** `data-engineer`
- **Dependencies:** `T03`

## Objective
Implement M5 Tool Layer (sole internet exit), M4 Scouts (`>= 3` sources), M6i repeatable ingestion (`>= 1,500` cards), M6 Hybrid RAG, and M7 Niche & Trend Analyst.

## Requirements
- **M5:** Connectors (`POST /fetch`), domain allow-list, per-domain rate limits, `robots.txt` enforcement, response cache, sanitizer stripping model-directed instructions, `/health` & `/ready`.
- **M4:** Scheduled & on-demand scouts for `>= 3` public sources (e.g., Hacker News, GitHub, YC directory / Product Hunt / Reddit), internet access **strictly via M5**, per-source failure handling.
- **M6i:** Deduplicate, chunk, embed, index; repeatable without duplicates; **`>= 1,500` idea cards from `>= 3` sources**.
- **M6:** Hybrid search + reranking, filters (`date`, `source`, `niche`), stable `card_id` citations, freshness & coverage tracking, retrieval quality measured on **`>= 20` hand-written queries**.
- **M7:** Cluster cards into named niches, monthly time series (`rising` / `flat` / `saturated`), gap list & computed numeric features feeding M8 & M9.

## Implementation Checklist
- [ ] Build M5 Tool Layer with allow-list, `robots.txt`, rate limiter, cache, and injection sanitizer.
- [ ] Build M4 Scout connectors (`>= 3` sources) routing exclusively through M5.
- [ ] Build M6i idempotent ingestion pipeline and populate `>= 1,500` cards across `>= 3` sources.
- [ ] Build M6 Hybrid RAG retrieval service with reranker, metadata filters, and freshness/coverage endpoints.
- [ ] Build M7 Niche & Trend Analyst generating named niches, monthly time series, gaps, and numeric features.
- [ ] Author `>= 20` hand-written RAG evaluation queries and record retrieval metrics.

## Acceptance Criteria
- Re-running M6i on identical fetched data creates zero duplicate `idea_cards`.
- KB contains `>= 1,500` cards from `>= 3` distinct sources.
- M5 blocks non-allow-listed domains, respects `robots.txt`, and strips prompt-injection strings.
- M6 retrieval benchmark runs cleanly on `>= 20` hand-written queries.

## Required Tests
- M5 allow-list, `robots.txt`, rate-limit, and sanitizer injection unit tests.
- M6i deduplication/idempotency test & card count/source assertion.
- M6 retrieval quality evaluation on `>= 20` queries.
- M7 clustering & monthly time-series unit tests.

## Expected Deliverables
- M4, M5, M6, M6i, M7 services & ingestion scripts
- 20+ query RAG evaluation dataset and baseline metrics
