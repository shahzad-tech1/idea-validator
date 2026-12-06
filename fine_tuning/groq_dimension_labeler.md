# Dimension-split Groq draft labeler

This standalone runner accepts a JSON `ScoreRequest` and produces one JSON
`ScoreResponse`. Its output is an unreviewed draft. Retain the journal containing
the exact six requests, raw responses, and binding.

```powershell
python -m fine_tuning.groq_dimension_labeler --request-path request.json --rubric rubrics/rubric-v1-proposed.md --run-dir dimension-journal --output score-response.json --model MODEL_ID --batch-size 2 --token-budget 100000
```

The default dry run reads inputs and prints an estimate without writing files or
calling Groq. Live operation additionally requires `--live --confirm-free-tier
--approval PATH` and `GROQ_API_KEY`. The approval must bind the exact rubric.
An optional `--strict-schema` flag requests provider-enforced JSON schema on a
new journal. It does not establish that evidence supports a model's judgments.
For a new journal, `--check-evidence-v1` requests five separate check objects,
each with a status, evidence IDs and a rationale. Every supported or contradicted
check must have a supplied citation and nonblank rationale; unknown checks have
no citations. The runner retains these details in the resulting dimension reason
and applies the existing score and abstention rules. Fewer than three assessed
checks still abstain, and their check details remain in the reason. The flag is
bound to the journal and replayed during export and training validation; legacy
journals continue to use their original prompts and response format. Validation
cannot determine whether a citation actually supports a claim. Provider support
and output quality for this schema have not been verified by a hosted call.
The optional `--prompt-v2` adds general examples distinguishing a creator's
development effort from documented user spending on an actual workaround. The
setting is bound to new journals; it does not change the approved rubric. A
live GPT-OSS response still conflated those claims and was rejected on review.
The earlier non-strict pilot stopped on an invalid response; never reuse or
delete its journal to retry, and obtain authorization before any new API call.
The provider documents `none` reasoning only for Qwen3.8; a future GPT-OSS
pilot must choose a supported setting such as `--reasoning-effort low`. This
setting is bound to a new journal, and its token use and output quality remain
unverified until an authorized live run.
For `openai/gpt-oss-*` models the runner rejects the default `none` setting,
including during dry runs; specify `--reasoning-effort low` explicitly. A live
run using the built-in provider checks for a key before creating a reservation,
so a missing key does not leave an uncertain request. These local checks do not
verify model availability, provider compatibility, account billing, or limits.
Each invocation sends at most the batch size, counted in dimension requests. The
token budget applies to all reservations in the journal and uses request bytes
plus the output limit as a planning proxy, not a provider billing guarantee.
Live dimension requests from this checkout share `.groq-dimension-pacing/request.lock`
at the project root. The runner holds this lock while waiting a full 90 seconds
before every request, including the first, and until the call and its journal
writes finish. This conservatively spaces calls across journals, restarts and
legacy journals without relying on wall-clock timestamps. A concurrent attempt
fails before reserving a request; run it again after the lock is released. A
leftover global lock after interruption requires investigation of the process
and its journal before manual recovery. Never remove an active lock. Uncertain
requests still require reconciliation and are never automatically retried.
Dry runs and runs that cannot send do not wait. Pacing does not modify journal
bindings or provenance. Other checkouts, machines, and clients are not coordinated;
use one shared checkout for all dimension-labeler requests for the account.

Repeat the same command to resume. An interrupted request with a reservation
and no response has an uncertain outcome; investigate and recover its original
response before resuming. Invalid responses are retained and stop the run. Never
delete reservations to retry uncertain calls. A leftover lock also requires
investigation. Output is written exclusively only after all six responses pass
validation. A new journal can repeat previously attempted requests.

To export a completed journal into a new dataset, using the ID of the original
rule-teacher training row whose user message exactly matches the request:

```powershell
python -m fine_tuning.groq_dimension_labeler export --source-dir DATASET --example-id ID --rubric rubrics/rubric-v1-proposed.md --approval APPROVAL.json --run-dir dimension-journal --output-dir NEW_DATASET
```

Export is offline and does not modify the source dataset or journal. It copies
the held-out splits byte for byte and replaces only the selected training row.
The row records the source split hashes and the six response hashes. Training
rechecks the source dataset, journal binding, exact dimension prompts, and raw
responses against the approved rubric. Keep the source dataset and journal at
their recorded absolute paths. Hashes establish consistency, not provider or
reviewer identity. Existing human review and training coverage requirements
still apply; export does not approve the draft.

Each exported row records the rubric version and, for each dimension, the
provider-reported UTC creation time, prompt/completion/total token counts, and
the local dimension-response validation result. The label generation date is
the latest provider-reported response date only when all six dates are known;
token totals are summed only when that field is present for all six responses.
Missing fields remain `null`; reservations are not token consumption. Training
recomputes these fields from the raw envelopes and reruns validation. The
timestamps and usage are provider-reported, not independently verified, and
passing validation does not establish that the evidence supports the score.
Earlier dimension exports without these fields fail the updated gate; export
again into a new directory from the unchanged source dataset and journal.

Export and training require the exact approval binding recorded when the journal
was created. A different approval record for the same rubric is not equivalent.
Use the actual human approval record; do not alter old journals or approvals to
make a mismatch pass.

For an enriched request, first create a separate source dataset:

```powershell
python -m fine_tuning.groq_dimension_labeler prepare-enriched --source-dir DATASET --example-id ID --request-path ENRICHED_REQUEST.json --output-dir ENRICHED_SOURCE
```

By default the request must preserve the original idea, rubric and evidence,
adding evidence after the original items. For independently verified corrections
to existing excerpts, add `--allow-evidence-corrections`; the idea and rubric
must still be unchanged. This flag does not itself verify the source. This step updates the training row's request and
content hash, regenerates its rule-teacher draft, clears its embedded review flag,
and checks split contracts. The held-out files remain byte-for-byte unchanged.
Use `ENRICHED_SOURCE` for export and keep it for provenance validation. Existing
reviews for the original message content do not review the enriched row. Exact
URL and lexical checks do not establish source relevance or semantic separation;
review the evidence and held-out overlap independently before relying on it.

Review records bind the row ID and message content hash, not the row's provenance
metadata, rubric approval or individual journal files. The loader independently
validates provenance, and the training run records split and review hashes; these
checks do not establish that a reviewer inspected that provenance or verify an
attestation's identity. A human correction is accepted only through the existing
content-bound review gate; its review record does not itself bind the journal.

The opt-in `--check-evidence-v2` format asks for a status, evidence ID, exact
quote, rationale and direct/inference basis for each check. The journal binding
records the version; earlier journal formats retain their legacy replay behavior.
Invalid citations, non-substring quotes and inferences become unknown. Supported
competition checks 2?4 and risk checks 1?4 additionally require explicit review
and scope words in the quote; demand check 4 requires user, workaround and
spending language. These lexical gates are necessary conditions only: they do
not verify relevance, scope, or entailment. Human review remains necessary.
Export provenance records each original check and its resulting status and
transformation reason, and replay verifies those records. Dry runs make no calls.

V2 live calls and exports support exactly two pinned OpenAPI authentication
pilot inputs: `openapi-auth-demand-v4.request.json` (SHA-256 prefix `4f18b914`)
and `openapi-auth-independent.request.json` (SHA-256 prefix `c57ec8ab`).
The verifier accepts only those exact request bytes. It does not provide archive
verification for the full 300-example dataset: v2 calls and exports for other
inputs are blocked, so the current implementation is not ready for labeling
the full dataset. Supporting additional inputs requires source-specific archive
verification and tests; no dataset-wide proof is implied. The verifier hashes the archived bodies and checks each quote
against its specific Hacker News item or README. Other requests fail closed.
The independent-auth request additionally requires its separately archived
comment. V2 journals bind the verifier implementation and archive proof; replay
rechecks both and rejects missing or changed bindings. Existing unbound v2
journals cannot be exported or replayed as verified. Earlier formats remain
legacy. A journal review hold also blocks provenance validation. Archive checks
establish content matching, not source authenticity or semantic support.
