# T06 / M10 assignment compliance checklist

This checklist was reconciled against `PDF Project.pdf`, `PDF Project_Guide.pdf`,
and `tasks/06-agents-and-ai.md` on 2026-12-05. It reports repository evidence,
not intended work. `Complete` means the requirement is demonstrated by an
artifact or test; `Provisional` means the engineering step exists but the
assignment gate is not satisfied; `Partial` means some implementation exists;
`Blocked` means genuine external or human evidence is still required.

| Requirement | Status | Evidence and limitation |
|---|---|---|
| M3 Discover/Validate state machines, retries, timeouts, budget pause, selective rerun and tracing | Partial | Local orchestration, budget and trace components exist; complete live acceptance remains unverified. |
| M8 debate, maximum three rounds, evidence-backed gaps and defeated-idea removal | Partial | Components and tests exist; genuine end-to-end debate evidence remains unverified. |
| M9 four scorer lanes, six dimensions, versioned rubrics and evidence-or-abstain | Partial | Schemas, rubrics, abstention and focused tests exist; the trained scorer has no assessed numeric targets. |
| One rubric per dimension with 0–5 anchors and worked examples | Partial | Approved combined rubric is recorded; six separately reviewed rubric files and worked examples still need human cross-check. |
| At least 300 training examples covering dimensions and score levels | Provisional | 300 scorer draft rows exist, but all 1,800 dimension targets are abstention placeholders; this is not a usable level-balanced labelled set. |
| Hosted drafts and at least 60 checked/corrected by hand | Blocked | Six complete hosted drafts are preserved; one response is incomplete; no genuine human training reviews are recorded. |
| Idea-disjoint train/validation/test split and separate checked test set | Partial | Mechanical ID/text/evidence checks show no exact cross-split overlap; semantic independence and human-checked references remain open. |
| 1B–3B LoRA/QLoRA training with recorded settings and reusable adapter | Provisional | Qwen2.5-1.5B provisional run completed: 3 epochs, 90 steps, 513.92 seconds; it used unreviewed abstention-heavy drafts and is not official assignment training. |
| M10 service with `/score`, `/health`, `/ready`, validation/retry/fallback | Partial | Real local adapter loading and in-process HTTP `/score` returned 200; container, hosted fallback and live deployment acceptance remain unverified. |
| Base/fine-tuned/hosted comparison on checked test with MAE, within-one, validity, evidence IDs, latency and cost | Blocked | Base/tuned preliminary 60-row measurements exist; all references abstain, so numeric accuracy is N/A; hosted and human-grounded comparison is unavailable. |
| M12 claim checks, injection defense, input rail and budget approval | Partial | Local implementations and tests exist; full deployed acceptance remains unverified. |
| Report, required screenshots, AI log, three ADRs and signed contribution table | Blocked | Report, packet, historical captures and screenshot instructions exist; required current screenshots and both genuine signatures are not present. |

## Verified provisional model result

Under identical 1,024-token generation conditions on 60 unreviewed held-out
rows, the base model produced 0/60 schema-valid `ScoreResponse` objects and the
provisional adapter produced 60/60. The tuned model abstained on all 360
dimensions and cited no evidence IDs. These are contract-following results,
not numeric accuracy results. The 128-token run was truncated; 1,024 tokens is
the preserved configuration.

## Honest count

Across the 12 rows above, 0 are fully assignment-complete, 9 are provisional or
partially evidenced implementation, and 3 are blocked at an assignment-gate
level. This count is a transparent checklist count, not a claim
that the whole project is 0% complete; the broader repository has additional
verified module and test evidence.

No human review, signature, hosted label, numeric metric, or deployment result
is inferred from a draft, fixture, configuration, or model schema-validity
result.
