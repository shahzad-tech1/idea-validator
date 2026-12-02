# ADR-003: Fine-Tuned Small Scoring Model (M10) with Hosted Fallback

- **Status:** Proposed (Draft — to be finalized in Task 02 / Task 06)
- **Date:** 2026-12-01
- **Owner:** Muhammad Ali (24i-3158)

## Context
M9 Validation agents must score rubrics consistently across hundreds of runs (including nightly AgenticOps evaluations and Discover candidate filtering) without incurring prohibitive latency/API costs, while remaining resilient if local GPU/CPU inference is overloaded or unavailable.

## Decision
Serve a fine-tuned 1B–3B LoRA/QLoRA model inside M10 (`>= 300` training examples, `>= 60` human-verified) using versioned rubrics, paired with a configurable fallback to a hosted LLM API when M10 is unavailable or exceeds latency/timeout thresholds. Benchmark base vs. fine-tuned vs. hosted models in M10t/M13.

## Consequences
- **Positive:** Low marginal cost for scoring, demonstrable fine-tuning lift in final report, resilient availability during demos/CI.
- **Negative:** Must maintain schema parity between local M10 and hosted fallback outputs, and track active model version in AgenticOps traces and M2 cache keys.
