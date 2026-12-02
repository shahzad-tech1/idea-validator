# ADR-002: Per-Module Containerization and M5-Only Egress Isolation

- **Status:** Proposed (Draft — to be finalized in Task 02 / Task 11)
- **Date:** 2026-12-01
- **Owner:** Shahzad Ahmad (24i-3090)

## Context
Scouts (M4) fetch external data from public sources (YC directory, Hacker News, GitHub, Product Hunt, Reddit). Direct outbound internet access from agent/orchestrator pods increases prompt-injection, SSRF, rate-limit violation, and scraping compliance risks.

## Decision
Deploy each module in its own container on Kubernetes (exceeding the minimum 6 distinct service images requirement), expose only M1 externally, and enforce a Kubernetes `NetworkPolicy` allowing outbound internet egress **exclusively from M5 (Tool Layer)**. M5 centralizes domain allow-lists, `robots.txt` compliance, rate limiting, response caching, and prompt-injection sanitization.

## Consequences
- **Positive:** Verifiable egress control (`NetworkPolicy` test), single audit point for `robots.txt` and rate limits, defense-in-depth against injection payloads.
- **Negative:** Adds one network hop for M4/on-demand evidence fetches and requires disciplined K8s service discovery & DNS allowance in `NetworkPolicy`.
