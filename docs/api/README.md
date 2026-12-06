# API and Inter-Module Contracts

This document is the T02 contract baseline. Every request and response is JSON validated by the shared Pydantic models in services/shared/schemas.py. Every service exposes GET /health and GET /ready. Routes marked partial are contract targets whose local adapter intentionally returns a documented not-implemented response.

## Public M1 gateway

| Method | Path | Request | Response |
|---|---|---|---|
| POST | /auth/register | email, password | user_id, token |
| POST | /auth/login | email, password | user_id, token |
| GET | /profile | bearer token | StudentProfile |
| PUT | /profile | StudentProfile fields | StudentProfile |
| POST | /discover | profile, niche_wish | run_id |
| POST | /validate | idea, profile | run_id |
| GET | /runs/{id} | none | run status/result |
| GET | /runs/{id}/events | none | SSE progress events |
| POST | /runs/{id}/answer | answer | run status |
| POST | /runs/{id}/approve | decision | run status |
| POST | /ideas/{id}/challenge | claim, evidence_ids | new run/version (partial; current adapter returns 501) |
| POST | /ideas/{id}/whatif | proposed change | versioned VerdictOutput (partial; current adapter returns 501) |
| GET | /ideas | filters | idea list |
| GET | /ideas/{id}/versions | none | version list |
| GET | /compare | idea IDs | six-dimension comparison |
| GET | /metrics | none | basic local counters; Prometheus export is a deployment target |

SSE events use JSON data with event type, run_id, step_id, agent, status, cost_usd, and message fields.

## Internal service endpoints

| Module | Method | Path | Contract |
|---|---|---|---|
| M5 | POST | /fetch | FetchRequest -> FetchResponse |
| M6 | POST | /search | SearchRequest -> SearchResponse |
| M10 | POST | /score | scoring input -> one or more DimensionScore |
| M11 | POST | /verdict | VerdictInput -> VerdictOutput |
| M11 | POST | /whatif | VerdictInput -> VerdictOutput |
| M12 | POST | /check | GuardrailRequest -> GuardrailResponse |
| M13 | POST | /trace | TraceRecord -> trace acknowledgement |
| M13 | GET | /runs/{id}/trace | none | trace records |

## Core schemas

### StudentProfile

Required fields: user_id, skills, hours_per_week, weeks_available, team_size, compute, goal, profile_version. Optional field: interests.

### IdeaCard

Required fields: id, name, summary, problem, customer, source, url, text. Optional fields: niche_tags, stage, funding_usd, published_at, fetched_at.

### EvidenceItem

Required fields: evidence_id, card_id, quote, source, url, retrieved_at.

### DimensionScore

Required fields: dimension, score (0–5), confidence (0–1), evidence_ids, reason, rubric_version. Optional fields: computed features and model. Dimensions are demand_pain, competition, differentiation, feasibility, risk, and learning.

### VerdictInput and VerdictOutput

VerdictInput contains idea_id, version, run_id, profile, all six DimensionScore objects, rubric_version, and profile_version.

VerdictOutput contains verdict, stability, score, confidence, gates, weights, thresholds, scores, weakest_dimension, what_would_make_go, sensitivity, versions, and gate details.

### TraceRecord

TraceRecord contains run_id, step_id, parent_step, agent, kind, tool, input, output, token counts, cost, latency, retries, model, cache_hit, error, timestamp, and rubric_version.

## Contract rules

- Unknown JSON fields are rejected.
- Scores and confidence values are range-validated.
- A VerdictInput must contain each of the six dimensions exactly once.
- Evidence IDs are mandatory for evidence-backed scores; scorers abstain when evidence is unavailable.
- M11 is deterministic and contains no LLM call path.

## AgenticOps endpoints

M13 exposes `POST /trace`, `GET /runs/{run_id}/trace`,
`GET /runs/{run_id}/summary`, `POST /budget/check`,
`POST/GET /registry/prompts`, `POST /drift`, and `GET /dashboard`. The trace
contract records cost, latency, tokens, retries, cache hits, errors, and
`rubric_version`; the dashboard returns aggregate metrics without raw prompt
or tool payloads. The public gateway does not proxy `/ops/dashboard`: its
global run identifiers and metrics require operator authorization, which the
gateway does not currently implement. Do not expose M13 to untrusted networks:
its endpoints do not authenticate callers. Compose keeps port 8013 on the
internal network only. Kubernetes uses a ClusterIP, but neither restriction
authenticates callers inside the cluster or Compose network.

To enable the dashboard safely, an administrator must first provision trusted
operator identities through a server-controlled role or external identity provider;
registration and profile updates must not grant that role. The gateway should
authenticate the session, check the operator role on every dashboard request,
and proxy to a network-restricted M13 service. Direct M13 access must also be
restricted, including trace, registry, budget, and drift endpoints. Verify missing
and ordinary-user credentials are denied, operator access succeeds, and role
revocation takes effect. No operator identity or provisioning mechanism is
currently defined, so the public dashboard route remains unavailable.

## T04 gateway behavior

The runnable gateway is `services/m1_gateway/main.py`; it is the public entry
point and includes the shared `/health` and `/ready` probes. M2 business logic
is delegated through the `services/m2_backend` service and repository layers.

Authentication uses `Authorization: Bearer <token>`. Passwords are stored as
PBKDF2-SHA256 hashes and tokens are HMAC-signed for the local gateway adapter;
production deployments must set `APP_ENV=production` and `API_TOKEN_SECRET` to
a managed, random secret of at least 32 characters. Startup rejects missing,
short, and known default secrets in production.

`PUT /profile` is a full replacement request. A successful update increments
`profile_version`, so callers must use the returned profile before starting a
new run. Versioned verdict cache keys from T03 prevent old profile/rubric
results from being reused. Invalid JSON is returned as FastAPI structured 422
validation errors; authentication and business errors use `{code, message}`
details. Requests over the gateway limiter receive HTTP 429.

Discover and Validate dispatch to M3, stream progress, and return completed
verdicts through the run result. See [workflow execution](WORKFLOW_EXECUTION.md)
for the current pipeline, provider configuration, and scoring limitations. The
Challenge and What-If routes intentionally return 501 until the T06/T08
workflow services are implemented; they do not claim a false successful result.

