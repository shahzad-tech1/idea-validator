# Discover and Validate execution

The gateway dispatches accepted runs to M3 `/execute`. M3 retrieves evidence
from M6, generates up to three scoped candidates through M8 for Discover, scores
through M9, and sends each validated six-dimension payload to M11 `/verdict`.
Validate accepts `idea`; `niche_wish` remains a compatibility fallback.

`POST /discover` and `/validate` return HTTP 202 with a queued run. Read
`GET /runs/{run_id}` for `status`, `result`, or `error`. The result contains
`ideas` (each with title, summary, full verdict), `evidence`, and `limitations`.
`GET /runs/{run_id}/events` streams ordered JSON SSE until completed/failed.
Dependencies use bounded timeouts with one retry for connection/timeout failures;
an incomplete or invalid dependency response fails the run with a visible error.
Terminal runs reject answer/approval mutation.

M6 accepts a source-linked IdeaCard JSONL file through `KB_CARDS_PATH`. The
default corpus is empty. Empty retrieval produces a completed
`INSUFFICIENT EVIDENCE` verdict, never an invented positive score. M8 generates
scoped concepts from retrieved text. M9 uses a transparent conservative evidence
rubric; it is not fine-tuned model inference. Returned citations must resolve
to retrieved evidence. The frontend displays this limitation with the result.
Its provisional scores do not authorize a business decision: the executor clears
decision confidence/citations for this fallback before calling M11, which returns
`INSUFFICIENT EVIDENCE`. A validated M9 scorer can be supplied using `M9_URL`;
its normal citations and confidence go through the same M11 contract checks.

M3 service URLs are configured by `M6_URL`, `M8_URL`, `M9_URL`, and `M11_URL`;
the gateway uses `M3_URL`. Defaults use internal Compose/Kubernetes service DNS.
No public internet egress is added to these services.

Accounts, profiles, and idea versions use the configured SQL repository. Run
status and progress events remain process-local, so a gateway restart loses
in-flight runs and their status even though completed saved ideas remain. Use a
single gateway replica until run state is shared. Challenge accepts an exact
excerpt from saved evidence; it does not perform semantic verification.
Trained-model inference and external collection remain separate work.

Discover's M8 response contains candidate evidence IDs and one rule-based
review round. The Gap Analyst and Skeptic select topic-related excerpts using
lexical cues; an M8 helper filters IDs and exact text against the supplied
evidence. M3 validates those references again before scoring and publishes the
review in a `debate` progress event attributed to M3/M8. This path does not
call M12 or run an independent critic. These passages are leads, not proof that a gap
exists or that an objection defeats an idea. There is no semantic adjudication,
revision, or multi-round debate in the configured provider; the intended fuller
debate remains incomplete.
