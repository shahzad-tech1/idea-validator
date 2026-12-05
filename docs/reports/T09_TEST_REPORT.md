# T09 Test and Replay Report

## Scope

T09 adds explicit `tests/security/`, `tests/integration/`, `tests/eval/`, and
`tests/e2e/` suites. The security suite uses a JSONL corpus of scraped-page
prompt-injection examples. The replay evaluator compares recorded event lists
exactly and reports the first mismatch index.

## Local verification

Run the complete suite with:

```text
pytest -q tests/unit tests/contract tests/integration tests/security tests/eval tests/e2e
```

The local E2E tests exercise deterministic service contracts for feasibility,
insufficient evidence, Challenge, and What-If. They do not claim that external
databases, browsers, model servers, or all ten deployed U journeys are running.
Those acceptance checks remain environment-gated until the corresponding
services and frontend test runner are available.
