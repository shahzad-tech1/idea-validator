---
name: rag-and-retrieval
description: Conventions for M4 Scouts, M5 Tool Layer sanitization, M6i Ingestion (>=1,500 cards), M6 Hybrid RAG, and M7 Niche/Trend Analyst.
---

# RAG and Retrieval Skill

## Egress & Ingestion Pipeline (`M4 -> M5 -> M6i -> M6 -> M7`)
1. **M5 Tool Layer (Sole Internet Exit):**
   - Enforce domain allow-list, `robots.txt`, per-domain rate limits, response cache.
   - Strip prompt-injection directives ("ignore previous instructions", system overrides) in sanitizer; tag fetched payloads as untrusted data.
2. **M4 Scouts:**
   - Collect from `>= 3` sources (YC directory, Hacker News, GitHub, Product Hunt, Reddit) strictly via M5.
   - Support scheduled (`CronJob`) and on-demand runs with per-source error isolation.
3. **M6i Ingestion:**
   - Deduplicate -> chunk -> embed -> index; repeatable without duplicate cards.
   - Target `>= 1,500` idea cards across `>= 3` sources.
4. **M6 Knowledge Base:**
   - Hybrid search (dense vector + lexical/BM25) + reranking.
   - Filters: `date`, `source`, `niche`. Every chunk returns stable `card_id` for citations.
   - Track freshness & coverage; evaluate retrieval quality on `>= 20` hand-written queries.
5. **M7 Niche & Trend Analyst:**
   - Cluster cards into named niches, compute monthly time series (`rising` / `flat` / `saturated`), extract gap lists and numeric features for M8/M9.
