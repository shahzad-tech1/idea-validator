# Coding Standards

1. **Layered Backend Architecture (M2 & Services):** Follow `routes -> services -> repositories` separation (as required by Description Sec. 4 / Assignment 1 pattern). Do not put SQL queries or external HTTP logic directly inside route handlers.
2. **Schema Validation:** All inter-module JSON payloads and API boundaries MUST use strict Pydantic / JSON Schema validation.
3. **No LLM in M11:** The Verdict Engine (M11) MUST remain 100% deterministic plain code with zero LLM calls. Rules and weights load from config (`ConfigMap` in K8s).
4. **Code Clarity & Size:** Keep functions single-purpose, shallowly nested, and readable. Extract shared helpers rather than duplicating logic.
5. **Runtime Configuration:** No hardcoded URLs, ports, or environment-specific credentials. Every service exposes `/healthz` (liveness) and `/readyz` (readiness).
6. **Cache Key Discipline:** Any Redis key for verdicts/scores MUST include `profile_version` and `rubric_version` and expose cache hit metadata.
7. **Evidence Discipline:** Every agent claim, gap, or score must carry `evidence_ids` referencing M6 IdeaCards; scorers abstain when evidence is missing.
