---
name: rag-and-retrieval
description: Implementation blueprint for M5 Tool Layer sanitization, M4 Scouts, M6i idempotent ingestion (>=1500 cards), M6 Hybrid RAG, and M7 Niche Analyst.
---

# RAG and Retrieval Skill

## 1. M5 Tool Layer (Sole Controlled Internet Exit)
- Enforce domain allow-list (`M5_ALLOWED_DOMAINS`), `robots.txt` parsing, per-domain token-bucket rate limits, and Redis/HTTP response caching.
- **Sanitizer:** Strip instruction-like patterns (`ignore previous instructions`, `system:`, `<|im_start|>`, hidden prompt blocks) and wrap payloads with untrusted-data provenance metadata before returning to M4/M6i.

## 2. M4 Scouts & M6i Ingestion (`>= 1,500` cards, `>= 3` sources)
- Supported public sources: Hacker News (Firebase/Algolia API), GitHub API, YC Directory, Product Hunt API, Reddit (allowed endpoints). **All HTTP calls go through M5.**
- `IdeaCard` required fields: `card_id`, `source`, `canonical_url`, `content_hash` (SHA-256 for deduplication), `published_at`, `title`, `problem`, `features`, `complaints`, `niche`.
- **Idempotency:** Upsert by `content_hash` / `canonical_url` so re-running M6i creates 0 duplicates.

## 3. M6 Hybrid Knowledge Base & Evaluation
- Retrieval combines dense vector similarity + lexical/BM25 score (e.g., Reciprocal Rank Fusion) + reranker.
- Mandatory query filters: `date_from`/`date_to`, `source`, `niche`.
- Track freshness (latest `published_at` per source) and coverage (card count per source/niche).
- Evaluate retrieval (`Recall@5`, `MRR@10`) on **`>= 20` hand-written queries** with expected `card_id`s / niches.

## 4. M7 Niche & Trend Analyst
- Cluster cards into named niches, build monthly count time series, label trend (`rising`, `flat`, `saturated`), extract gap lists, and compute deterministic features (competitor count, complaint frequency, recency) for M8 & M9.
