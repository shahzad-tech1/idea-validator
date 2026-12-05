# T06 Resume State

Use `fine_tuning/OVERNIGHT_PROGRESS.md` as the detailed continuity record.

## Exact resume point

The 10-example full-score GPT-OSS pilot was prepared, but the first live request
was blocked before connection by Windows (`WinError 10013`). No request bytes
were sent. Its exact reservation is preserved as `000000.unsent.request.json`
with a `known_not_sent` reconciliation record. A network-enabled retry was
requested from the automatic permission reviewer; the review timed out. Do not
claim that a pilot response exists.

- journal: `fine_tuning/gpt-oss-pilot-journal-20261205`
- output: `fine_tuning/gpt-oss-pilot-20261205`
- source: `fine_tuning/data/t06-hn-archived-title-corrected-rubric-source`
- model: Groq `openai/gpt-oss-20b`
- rubric: `rubrics/rubric-v1-proposed.md`, approved SHA-256 `54f3f77464c66fd292916d8466c926b87d669332d46559d74b3e52a69f66cb73`
- output cap: 800 tokens/request; shared 90-second minimum pacing.

Before resuming, inspect the journal. The known-unsent reservation may be retried
only after the approved network-enabled execution is available; preserve its
reconciliation and journal. A 429, truncation, schema failure, integrity
problem, or unexpected charge stops live calls.

After the pilot, if results are usable drafts and do not show zero numeric coverage, run the 300-target `fine_tuning.hosted_labeler` continuation with a persistent run directory and bounded batch size. Respect Groq free-tier limits and stop on 429. Existing reservations/raw responses are the source of truth. Export into a new output directory only after the journal is complete.

Human review and official assignment fine-tuning remain blocked until genuine human checks exist. The user has authorized a separate full provisional QLoRA run on suitable non-test draft data; never label that run official.

Do not commit model weights, secrets, virtual environments, or caches. The user authorized feature-branch commits and pushes; verify account and branch first and stage only reviewed project files.

## Provisional run state

- Completed adapter: `.tmp-t06-provisional-qlora-v2/adapter`
- Checkpoints: `.tmp-t06-provisional-qlora-v2/checkpoint-epoch-1`, `checkpoint-epoch-2`, `checkpoint-epoch-3`
- Run metadata: `.tmp-t06-provisional-qlora-v2/run.json`
- Preliminary predictions/evaluations: `.tmp-t06-provisional-qlora-v2/base-predictions.jsonl`, `tuned-predictions.jsonl`, `base-eval.json`, `tuned-eval.json`
- The provisional run is explicitly not official: training data was unreviewed/draft and the 60-row test references were not human checked. Both generated models produced 0 valid structured predictions under the strict evaluator.
- M10 local adapter loading and generation were exercised. Generation returned an incompatible object; schema validation rejected it, so fallback behavior remains necessary.
- Hosted continuation: `fine_tuning/gpt-oss-full-journal` and `fine_tuning/gpt-oss-full-recovered-partial`; preserve the journal and do not duplicate requests.

## Superseding finalization note (2026-12-05)

The authoritative preserved artifact is now
`models/artifacts/provisional-qlora-20261205/`. It contains the real endpoint
response and matching 1,024-token base/tuned evaluations: base 0/60 valid,
tuned 60/60 valid, with 360/360 tuned dimensions abstaining. The endpoint
response is HTTP 200 but abstaining and contains no supported numeric score.
The older temporary paths above describe historical work and are not the final
artifact location. Do not retrain, retry the incomplete hosted reservation, or
represent draft worksheets as human reviews without new verified evidence.
