# ADR-003: Fine-tuned Scoring Model with Hosted Fallback

Title: Small rubric-following scorer with a controlled fallback
Status: Accepted
Date: 2026-12-02
Owner: Muhammad Ali (24i-3158)

## Context

M10 must apply versioned rubrics consistently and cheaply, but local model availability may vary during development, CI, or a demo. All outputs must remain schema-valid and evidence-backed.

## Options

1. Use only a hosted model.
2. Use only a locally fine-tuned model.
3. Serve a fine-tuned 1B–3B model locally and fall back to a hosted model after one schema-validation retry.

## Decision

Choose option 3. M10 serves the fine-tuned LoRA/QLoRA artifact behind POST /score, /health, and /ready. Invalid JSON is retried once, then the hosted fallback is used and the fallback is traced. M10t records training settings and compares base, fine-tuned, and hosted models.

## Why

The local model gives predictable cost and latency while the fallback protects availability. Versioned rubrics, model identifiers, and evidence IDs keep outputs auditable.

## Cost

The project must maintain two inference paths, evaluation data, and fallback secrets. Large model weights stay outside Git.

## AI use

AI helped draft the comparison and fallback options. The team checked the 300-example, 60-human-check, schema-validation, and evaluation requirements against the supplied Guide.

