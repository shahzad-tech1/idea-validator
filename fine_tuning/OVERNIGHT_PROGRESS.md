# SCD Overnight Progress

Updated: 2026-12-05 (Asia/Karachi)

## Current state

- Branch: `feat/t06-reviewable-data`; remote `origin` is `shahzad-tech1/idea-validator`.
- Local branch was 8 commits ahead of origin at session start. No changes from this session have been committed or pushed yet.
- Preserve the extensive pre-existing product, deployment, frontend, dataset, model, and journal changes in the workspace. Stage only reviewed T06/M10 files.
- The user authorized free hosted labeling, provisional QLoRA on non-test draft data, testing, and feature-branch commits/pushes. No paid service, fabricated evidence/reviews, destructive Git operation, force-push, or main-branch change is authorized.

## Completed before this session

- Human rubric approval exists and still matches `rubrics/rubric-v1-proposed.md` (SHA-256 `54f3f77464c66fd292916d8466c926b87d669332d46559d74b3e52a69f66cb73`).
- Dataset candidate `fine_tuning/data/t06-hn-archived-title-corrected-rubric-source` has 360 training rows (300 scorer rows and 60 curated rows), 30 validation rows, and 60 test rows. Assignment does not prescribe fixed validation/test counts.
- Latest archived-source audit for the 300 scorer ideas: 188 source verified, 84 partial, 15 unavailable, 13 insufficient. These categories verify provenance/text matching only, not semantic entailment, evidence relevance, or score correctness. See `fine_tuning/scorer_hn_title_correction/REPORT.md`.
- Public evidence work includes 95 archived GitHub README responses (84 already selected into dataset evidence), 100 archived HN threads and 300 comment observations (44 selected comments represented in current candidate), and an archived YC OSS directory with 87 corrected records. These are source claims, not ground truth.
- A separate GPT-OSS dimension-split pilot has 8 raw responses; 7 passed mechanical checks and 1 heatmap response failed strict quote matching. The 7 complete responses abstained; no numeric coverage was demonstrated. A single Bose hosted draft was exported; it is unreviewed.
- Qwen2.5-1.5B-Instruct is already downloaded and SHA-verified. CUDA/NF4 and the separate 11-step experimental QLoRA run succeeded. Do not repeat setup or experimental training.
- Genuine training reviews recorded: 0. Held-out test reviews recorded: 0. Official training has not started.

## Work in this session

- Audited the original PDFs, `tasks/06-agents-and-ai.md`, and `T06_COMPLIANCE.md`. Mandatory T06 requirements include >=300 hosted-draft training examples, >=60 manually checked/corrected examples, training/test idea disjointness, six score dimensions and levels in the training set, local 1B-3B LoRA/QLoRA serving, hosted fallback, and comparison on hand-checked test examples. The assignment does not require 300 human reviews or a fixed test-set size.
- Verified the configured Groq endpoint without displaying the key; `openai/gpt-oss-20b` is available. The user previously confirmed the account is Free tier. Official published base limits are 30 RPM, 1,000 RPD, 8,000 TPM, 200,000 TPD; observed separate output limit is 1,000 OTPM. Each live completion is capped at 800 output tokens and calls are spaced by at least 90 seconds.
- `fine_tuning/hosted_labeler.py`: GPT-OSS now uses `reasoning_effort=low`, strict JSON Schema, approved deterministic score calculation, and uncalibrated confidence tiers (`0.4` for 3-4 assessed checks, `0.6` for 5, one-tier downgrade for single-source evidence). Groq production calls reuse the shared 90-second cross-journal lock. Qwen behavior remains unchanged.
- `fine_tuning/groq_dimension_labeler.py`: historical journal replay accepts only its exact pinned runner hash, historical hosted-validator digest, and unchanged score-policy hash; replay documents use of the current compatible deterministic response parser because old hosted-validator source bytes are no longer in this checkout.
- M10 subagent work in `services/m10-scorer/main.py` and tests: adapter loading falls back to the base tokenizer if the adapter has no tokenizer files; readiness requires a configured local model/adapter or hosted fallback; evidence-ID metrics exclude citations from schema-invalid predictions.
- Focused run passed 131 tests before enabling strict GPT-OSS schema; then 37 relevant hosted-labeler and archive tests passed after that change. One existing Starlette/httpx deprecation warning.
- Dry-run selection for the new 10-row GPT-OSS full-score pilot: source-balanced across GitHub, HN, YC; proxy reservation 74,053 bytes-plus-output-cap units for ten requests; exact per-provider token usage is not known until responses arrive.
- **Live pilot status:** Windows denied the first socket before connection (WinError 10013). The reserved request was preserved and reconciled as known-not-sent; no API request or response exists. The network-enabled execution then timed out in automatic permission review. The 300-row full-run dry-run succeeds: 300 requests, 2,233,381 reservation-proxy units, with no tokenizer or billing claim. No full labeling has begun.

## Pending work and next actions

1. Resume the authorized live pilot only when network-enabled execution is permitted. Inspect actual raw responses and provider usage, schema, citations, check/status and score distributions. Semantic errors are review flags, not automatic grounds to discard the entire pilot. Stop on 429, truncation, invalid schema, integrity failure, charge or unexpected provider behavior.
2. If drafts are usable with human review, continue the authorized full 300-example hosted run on the same candidate, preserving split files and resumable journals. If the pilot has no useful numeric coverage, enrich/replace weak examples with legitimate archived evidence before scaling. Never manufacture positive labels.
3. Export only complete valid hosted drafts; create separate review packets for at least 60 training examples and selected held-out test examples. Do not create human review records.
4. Perform the authorized full-length **provisional** QLoRA run only on non-test, unreviewed hosted drafts, save it under a distinct experimental adapter, and label it provisional. Official training requires genuine checked training labels and assignment gates.
5. Generate base/provisional/hosted predictions on the held-out split, mark results preliminary until it is human-checked, and report only measured metrics.
6. Finish M10 real local inference/container verification when environment permits; update compliance and submission documentation with truthful statuses.
7. Run full tests; inspect/stage only intended files; verify Git identity and authenticated account, commit and push only to `feat/t06-reviewable-data`; record hashes and push status.

## Agent responsibilities in this session

- Assignment source audit: Russell.
- Hosted and journal audit: Faraday.
- QLoRA readiness audit: Kierkegaard.
- M10 implementation and focused tests: Volta.

No reviewer approval or contribution signature was created.

## Provisional full run completed (2026-12-05)

- A separate provisional QLoRA run completed on the non-test `.tmp-t06-draft/train.jsonl` mix: 237 eligible examples (60 curated claim examples and 180 rule-teacher scorer drafts), 3 epochs, 90 optimizer steps, rank 16, alpha 32, NF4, bfloat16 compute, gradient checkpointing, batch size 1, gradient accumulation 8, learning rate 2e-4, max length 1024.
- Adapter and resumable checkpoints are local under `.tmp-t06-provisional-qlora-v2/`; `run.json` records 513.92 seconds, 3,304.59 MiB peak allocated and 8,672 MiB peak reserved. This is provisional AI/draft training evidence, not official human-reviewed training evidence.
- Base and tuned prediction files were generated on the unchanged 60-row held-out draft split. Unofficial evaluator results are recorded under `.tmp-t06-provisional-qlora-v2/base-eval.json` and `tuned-eval.json`; both currently have 0 valid JSON/schema predictions against the unreviewed rule-teacher references, so no quality claim is made.
- M10 was exercised with the real local adapter: model loading/readiness succeeded and generation returned text, but the provisional model did not emit the required `ScoreResponse` schema. M10 validation rejected it as designed; hosted fallback remains the path for production-quality scoring.
- The full Groq hosted-labeling continuation is running separately from `fine_tuning/gpt-oss-full-journal` with durable checkpoints. It is not a prerequisite for the provisional run and remains subject to provider validity and free-tier limits.

## Finalization snapshot (2026-12-05)

- The completed provisional run is preserved under `models/artifacts/provisional-qlora-20261205/`; its adapter matches epoch 3 and its recorded run is 3 epochs, 90 optimizer steps and 513.92 seconds.
- Matching 1,024-token evaluation is recorded: base 0/60 schema-valid, tuned 60/60 schema-valid; tuned dimensions 360/360 abstained with zero citations. These are unreviewed preliminary contract results, not accuracy metrics.
- The bounded evidence-first improvement attempt found no defensible three-check numeric target. The two conditional pilot candidates remain drafts and no retraining was performed on them.
- Six complete full-run hosted drafts and one incomplete response remain preserved; all are unreviewed and the complete recovered drafts abstain on all dimensions. No paid continuation was attempted.
- Human-review worksheets remain worksheets only: genuine training reviews and held-out reviews recorded = 0.
- The organized hand-off is `docs/submission/final/`, with a final checklist, artifact manifest, reproduction commands, hosted journal status and screenshot instructions. Current required screenshots and signatures remain human actions.
- Next action is final verification, targeted staging, commit and push to `feat/t06-reviewable-data`; do not restart training or overwrite the journal.
