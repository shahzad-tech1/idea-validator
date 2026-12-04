# Fine-tuning: reviewable drafts, not a trained model

The expanded draft in `fine_tuning/data/t06-scorer-300-evidence` has 360 training, 30
validation and 60 held-out test examples. Training contains 300 scorer examples
and 60 separate curated claim checks. The original `fine_tuning/data` splits are
preserved, including the exact held-out test and validation files. All are
drafts with zero recorded human reviews. All 2,340 generated scorer dimensions currently abstain
(score 0, confidence 0, no decision citations). This is **not a useful or
approved scoring dataset** and is not ready for training or official evaluation.

## Generate and audit

The hosted labeling commands, per-run budget reservations and no-retry
checkpoint rules are in [hosted_labeler.md](hosted_labeler.md). Hosted drafts
require a separate approved rubric before any live request; a dry run makes no
network calls. The existing abstaining rule-teacher rows are not hosted labels.

From the repository root, generate a new draft into an empty directory; this
command refuses to overwrite existing splits or a manifest:

```powershell
python -m fine_tuning.prepare_dataset --output-dir fine_tuning/draft-next
python -m fine_tuning.audit_dataset --data-dir fine_tuning/draft-next --output fine_tuning/draft-next/audit.json
python -m fine_tuning.export_reviews --data-dir fine_tuning/draft-next --split train --scorer-only --limit 60 --format markdown --output fine_tuning/draft-next/train-review.md
python -m fine_tuning.export_reviews --data-dir fine_tuning/draft-next --split test --scorer-only --format markdown --output fine_tuning/draft-next/test-review.md
```

The audit validates message schemas, IDs, content hashes and citation
membership and checks lexical near-duplicates and shared evidence across splits.
It does not verify entailment, factual accuracy or semantic independence: people
must inspect every example. Exact/near duplicate and source checks cannot prove
that related ideas are independent. Snapshots and their provenance are described
in data/kb/README.md; original API response bodies were not retained.

## Scoring and review

The [proposed rubric](../rubrics/rubric-v1-proposed.md) supplies draft 0–5
anchors, hypothetical examples and confidence rules that require human approval
and calibration. The experimental scorer requires explicit opt-in and assessed
evidence; its output is not approved for production or use as a training label.
The production rule scorer does not turn lexical leads into scores, claim
semantic support, or award confidence. Missing evidence means abstention (zero confidence, no citations),
not a finding of low demand, low competition or low risk. The zero score is a
schema placeholder, not an assessed quality score.

Reviewers must independently inspect the idea, profile, source URL and exact
excerpt, proposed answer, reason, citations, scores and confidence. Review and
approve defensible rubric anchors first, then replace incorrect or abstaining
answers only when the evidence supports them. Do not invent source claims,
reviewer identities, review dates or attestations. Curated claim examples and
scorer examples remain different tasks; curated reviews do not satisfy the
scorer training gate.

The export contains example_id, content_sha256, origin, input (idea and source
evidence), proposed_answer and current review state. Reviewers can create an
answer JSON file and produce a corrected *new* split file:

```powershell
python -m fine_tuning.correct_draft --input fine_tuning/draft-next/train.jsonl --output fine_tuning/draft-next/train-corrected.jsonl --id EXAMPLE_ID --answer path/to/corrected-answer.json
```

This changes the content hash and clears approval. Assemble a new complete
working directory containing the corrected train.jsonl and the unchanged
validation.jsonl and test.jsonl, without overwriting existing material. Re-run the
audit, then have a reviewer inspect the *new* content before recording a review.
Never transfer an old approval to changed content.
Keep previous review files as an audit archive. For a corrected version, prepare
a new current review file with at most one record per example ID; a stale or
rejected record cannot be combined with a new acceptance for that same ID.

Create fine_tuning/reviews/human.jsonl only with real review records, one JSON
object per line, with example_id, content_sha256, reviewer_kind (human),
reviewer, note, decision (accepted or rejected), reviewed_on (YYYY-MM-DD), and
attestation_ref. Duplicate IDs, stale content, missing fields and conflicting
records are rejected. Rejected rows are not counted and must be corrected or
removed before training. Attestation references must point to real, verifiable
records; software checks presence, not whether a person actually reviewed it.
Records apply separately to train, validation and test examples. The test set
must remain excluded from training and hyperparameter selection.

The trainer requires at least 300 hosted-model draft scorer examples, at least
60 of them accepted by humans, and non-abstaining evidence-backed coverage of
all six dimensions and score levels across the training set. The remaining
unreviewed examples are identified as AI drafts; rejected examples are not
allowed in the training split. Curated claim examples do not count toward the
scorer requirement. The guide also requires an independently human-checked
held-out test set for evaluation; training reviews do not satisfy that need.
Official test evaluation requires every selected test example to be accepted by
a human. A distinct human-labelled verdict tuning set is also required by the
project and must not be used for training. No model weights, review identities,
predictions, or metrics are supplied or fabricated.

## Future training, prediction and evaluation

Only after the review and coverage gates pass, use a suitable 1B–3B chat model
and an environment with compatible PyTorch, transformers, datasets, peft,
accelerate and trl. No training has been run or verified here:

```powershell
python -m fine_tuning.train --model MODEL_ID --model-revision IMMUTABLE_REVISION --output PATH_TO_EMPTY_ADAPTER_DIR --data-dir fine_tuning/draft-next --reviews fine_tuning/reviews/human.jsonl --rubric rubrics/rubric-v1-proposed.md --rubric-approval PATH_TO_REAL_HUMAN_RUBRIC_APPROVAL.json
python -m fine_tuning.predict --model MODEL_ID --model-revision IMMUTABLE_REVISION --examples fine_tuning/draft-next/test.jsonl --output base-predictions.jsonl
python -m fine_tuning.predict --model MODEL_ID --model-revision IMMUTABLE_REVISION --adapter PATH_TO_ADAPTER --examples fine_tuning/draft-next/test.jsonl --output tuned-predictions.jsonl
```

For a hosted model, collect actual responses on the same test examples as JSONL
with id and raw response fields; record actual latency_ms and cost_usd if
available. Never supply estimated values as measurements. For each prediction
file, run the command below with its own model name and output path:

```powershell
python -m fine_tuning.evaluate --examples fine_tuning/draft-next/test.jsonl --predictions base-predictions.jsonl --reviews fine_tuning/reviews/human.jsonl --train fine_tuning/draft-next/train.jsonl --validation fine_tuning/draft-next/validation.jsonl --model BASE_MODEL --output base-eval.json
python -m fine_tuning.evaluate --examples fine_tuning/draft-next/test.jsonl --predictions tuned-predictions.jsonl --reviews fine_tuning/reviews/human.jsonl --train fine_tuning/draft-next/train.jsonl --validation fine_tuning/draft-next/validation.jsonl --training-run PATH_TO_ADAPTER/run.json --model TUNED_MODEL --output tuned-eval.json
python -m fine_tuning.evaluate --examples fine_tuning/draft-next/test.jsonl --predictions hosted-predictions.jsonl --reviews fine_tuning/reviews/human.jsonl --train fine_tuning/draft-next/train.jsonl --validation fine_tuning/draft-next/validation.jsonl --model HOSTED_MODEL --output hosted-eval.json
python -m fine_tuning.compare --base base-eval.json --finetuned tuned-eval.json --hosted hosted-eval.json --output comparison.json
```

Use --unofficial only for a clearly labelled draft evaluation without claiming
human-reviewed quality. Reports compare schema and JSON validity, citation
membership, score agreement, confidence and abstention; citation membership is
not semantic grounding. Missing latency or cost is reported as unavailable.
The comparison requires matching held-out references, reviews, split hashes,
rubric and evaluation configuration.
The tuned model's recorded run.json must match the exact split hashes used for
evaluation. This binds the report to supplied metadata; it cannot prove the
contents or training history of an external model. Base and hosted model
provenance and possible contamination must be assessed separately.

M10's /score endpoint still returns 501. Training, adapter serving, hosted
fallback, model comparisons, and full deployment have not been verified.
