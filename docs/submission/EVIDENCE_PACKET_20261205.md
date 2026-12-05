# Submission evidence packet — 2026-12-05

This packet supplements the existing [project report](PROJECT_REPORT.md). It is a snapshot for human verification, not a statement that the assignment is complete. The report and its PDF predate some evidence below; do not assume the PDF incorporates this packet.

## Training and evaluation

An **unofficial provisional** QLoRA run used Qwen2.5-1.5B-Instruct and the non-test draft split: 240 input rows, of which 237 were eligible, across three epochs and 90 optimizer steps. The input mix comprised 60 curated rows and 180 rule-teacher rows; it was not the 300-example hosted-labeled dataset required for the assignment. [Run metadata](../../models/artifacts/provisional-qlora-20261205/run.json) and [recorded metrics](../../models/artifacts/provisional-qlora-20261205/metrics.jsonl) are the primary records. The [training loss graph](provisional-training-loss.png) plots the nine logged step values; they are sparse observations and do not establish generalization.

On the same 60-row unreviewed held-out draft split, both base and provisional adapter produced 0/60 valid JSON predictions and 0/60 schema-valid predictions under the strict evaluator. Mean recorded latency was 11,731 ms and 8,576 ms per prediction respectively (60 measurements each). Both results are [base](../../models/artifacts/provisional-qlora-20261205/base-eval.json) and [tuned](../../models/artifacts/provisional-qlora-20261205/tuned-eval.json) unofficial draft evaluations, not a quality comparison against human ground truth. MAE, within-one rate, evidence-ID share and cost per score are unavailable in these records. There is no comparable hosted result here. Invalid output is an observed failure case; it does not establish a valid score or an improvement.

## Dataset and review

The separate [candidate dataset manifest](../../fine_tuning/data/t06-hn-archived-title-corrected-rubric-source/manifest.json) binds 300 scorer training rows; the underlying corrected dataset also includes 60 curated training rows, 30 validation rows and 60 test rows. Its scorer outputs are rule-teacher drafts, not 300 hosted labels. The [source audit](../../fine_tuning/scorer_hn_title_correction/REPORT.md) classifies 188 of 300 scorer rows as source verified, 84 partial, 15 unavailable and 13 insufficient. This is provenance matching, not factual verification or score approval; semantic cross-split leakage remains unresolved.

[Training worksheet](../../fine_tuning/review_packets/candidate-train-60-20261205.md) and [held-out worksheet](../../fine_tuning/review_packets/candidate-test-20261205.md) each contain 60 selected scorer rows. They are unreviewed worksheets, not reviews. All selected answers include abstentions; a zero-confidence placeholder is not an assessed zero. Follow [human review instructions](../../fine_tuning/HUMAN_REVIEW.md), including source checks and hash-bound genuine decisions. Keep test decisions separate from training and model selection. The exact combined rubric has a recorded approval; that is separate from individual label review.

## Remaining submission evidence

- Obtain genuine checked/corrected labels and the required hosted drafts; perform official training only after the applicable gates are met. Evaluate base, tuned and hosted models against human-checked held-out references, including required quality, validity, citation, latency and cost measures.
- Establish the genuine knowledge-base corpus and retrieval evidence; synthetic fixture counts do not prove the live corpus requirement.
- Reconcile CI, deployment, browser and platform claims against current evidence. [CI evidence](../reports/CI_KUBERNETES_EVIDENCE.md) includes a historical green run and a separate later workflow failure; neither establishes current deployment acceptance.
- Verify screenshot inventory and captions, contribution history, genuine student signatures and report accuracy. Update and re-export the report PDF, then check its page limit and freshness. See [readiness notes](READINESS_NOTES.md).

No new training, hosted calls, human reviews, signatures, or deployment evidence were created for this packet.
