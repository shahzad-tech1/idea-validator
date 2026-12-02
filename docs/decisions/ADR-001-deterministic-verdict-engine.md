# ADR-001: Deterministic Verdict Engine

Title: Deterministic Verdict Engine (M11)
Status: Accepted
Date: 2026-12-02
Owner: Muhammad Ali (24i-3158)

## Context

Language models can drift, perform arithmetic inconsistently, and should not own the final GO/NO-GO decision. The project requires repeatable verdicts with hard gates, thresholds, confidence, and sensitivity reporting.

## Options

1. Let an LLM produce the final verdict.
2. Put scoring and verdict rules in one opaque model prompt.
3. Use evidence-backed model scores as input to a plain deterministic M11 engine.

## Decision

Choose option 3. M9/M10 produce six evidence-backed 0–5 scores. M11 alone applies the four hard gates, weighted score, confidence threshold, floor, sensitivity analysis, and what-if calculation. Rules are loaded from configuration and the engine has no LLM dependency.

## Why

The same input must produce the same verdict, every rule must be unit-testable, and the final decision must be explainable from stored scores and evidence.

## Cost

The team must maintain explicit schemas, versioned rules, and deterministic test cases. The engine itself has no model-token cost.

## AI use

AI helped draft the options and wording. The team checked the six dimensions, gate order, thresholds, and worked example against the supplied PDFs.

