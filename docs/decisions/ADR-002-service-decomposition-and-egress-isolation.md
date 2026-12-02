# ADR-002: Service Boundaries and M5-Only Egress

Title: Per-module containers with a controlled internet boundary
Status: Accepted
Date: 2026-12-02
Owner: Shahzad Ahmad (24i-3090)

## Context

Scouts and fetched pages are untrusted. Direct internet access from agents would make allow-listing, rate limiting, robots.txt compliance, caching, and prompt-injection defense difficult to audit.

## Options

1. Allow every service to access the internet.
2. Let scouts access the internet directly and sanitize later.
3. Route all external access through M5 and deny public egress for every other workload.

## Decision

Choose option 3. M1 is the only public application entry point. M4 scouts call M5, and Kubernetes NetworkPolicy permits public egress only for M5. Each application module has an independently deployable service boundary; M10t and M14 remain offline jobs/automation.

## Why

A single controlled egress point makes data-collection policy enforceable and provides a clear test for prompt injection, robots.txt, rate limits, and source attribution.

## Cost

M5 adds a network hop and must remain available. Kubernetes DNS and service-to-service exceptions must be maintained alongside the default-deny policy.

## AI use

AI helped compare the three topology options. The team verified the final boundary against the Guide’s M5 and Kubernetes requirements.

