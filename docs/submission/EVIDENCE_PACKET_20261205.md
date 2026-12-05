# Submission evidence packet — 2026-12-05

This packet supplements the existing [project report](PROJECT_REPORT.md). It is a snapshot for human verification, not a statement that the assignment is complete. The report summarizes this snapshot; its PDF is generated from the Markdown source. The underlying artifacts include untracked local files and must be preserved if this packet is shared.

## Training and evaluation

An **unofficial provisional** QLoRA run used Qwen2.5-1.5B-Instruct and the non-test draft split: 240 input rows, of which 237 were eligible, across three epochs and 90 optimizer steps. The input mix comprised 60 curated rows and 180 rule-teacher rows; it was not the 300-example hosted-labeled dataset required for the assignment. [Run metadata](../../models/artifacts/provisional-qlora-20261205/run.json) and [recorded metrics](../../models/artifacts/provisional-qlora-20261205/metrics.jsonl) are the primary records. The [training loss graph](provisional-training-loss.png) plots the nine logged step values; they are sparse observations and do not establish generalization.

The earlier 128-token tuned evaluation truncated every response. Under matching 1,024-token conditions on 60 unreviewed held-out rows, the base model produced 0/60 valid JSON or schemas (mean latency 14,450 ms), while the tuned model produced 60/60 valid JSON and six-dimension schemas (mean latency 24,319 ms). Every tuned dimension abstained and no evidence IDs were cited, so the nominal citation-membership rate does not demonstrate citation quality. All reference dimensions also abstained, so MAE and within-one accuracy are unavailable. Results are in [base-1024-eval.json](../../models/artifacts/provisional-qlora-20261205/base-1024-eval.json) and [tuned-1024-eval.json](../../models/artifacts/provisional-qlora-20261205/tuned-1024-eval.json). These are unofficial draft evaluations, not a comparison against human ground truth.

An in-process HTTP request to M10 `/score` using the local provisional adapter returned status 200 with six abstaining dimensions and no citations. This demonstrates the endpoint contract on that example, not evidence-backed scoring or deployed-cluster acceptance.

## Dataset and review

The separate [candidate dataset manifest](../../fine_tuning/data/t06-hn-archived-title-corrected-rubric-source/manifest.json) binds 300 scorer training rows; the underlying corrected dataset also includes 60 curated training rows, 30 validation rows and 60 test rows. Its scorer outputs are rule-teacher drafts, not 300 hosted labels. The [source audit](../../fine_tuning/scorer_hn_title_correction/REPORT.md) classifies 188 of 300 scorer rows as source verified, 84 partial, 15 unavailable and 13 insufficient. This is provenance matching, not factual verification or score approval; semantic cross-split leakage remains unresolved.

[Training worksheet](../../fine_tuning/review_packets/candidate-train-60-20261205.md) and [held-out worksheet](../../fine_tuning/review_packets/candidate-test-20261205.md) each contain 60 selected scorer rows. They are unreviewed worksheets, not reviews. All selected answers include abstentions; a zero-confidence placeholder is not an assessed zero. Follow the [submission review worksheet guide](HUMAN_REVIEW_WORKSHEET_GUIDE.md) and [human review instructions](../../fine_tuning/HUMAN_REVIEW.md), including source checks and hash-bound genuine decisions. Keep test decisions separate from training and model selection. The exact combined rubric has a recorded approval; that is separate from individual label review.

## Remaining submission evidence

- Obtain genuine checked/corrected labels and the required hosted drafts; perform official training only after the applicable gates are met. Evaluate base, tuned and hosted models against human-checked held-out references, including required quality, validity, citation, latency and cost measures.
- Establish the genuine knowledge-base corpus and retrieval evidence; synthetic fixture counts do not prove the live corpus requirement.
- Reconcile CI, deployment, browser and platform claims against current evidence. [CI evidence](../reports/CI_KUBERNETES_EVIDENCE.md) includes a historical green run and a separate later workflow failure; neither establishes current deployment acceptance.
- Verify screenshot inventory and captions, contribution history, genuine student signatures and report accuracy. Recheck the report and PDF against new evidence, then check the page limit and freshness. See [readiness notes](READINESS_NOTES.md).

No new training, hosted calls, human reviews, signatures, or deployment evidence were created for this packet.

## Additional pilot observations

The [six-dimension assessment](../../fine_tuning/evidence_pilot_public/SIX_DIMENSION_ASSESSMENT.md) describes scoped archival examples, mostly insufficient for scores. A [heatmap competition assessment](../../fine_tuning/evidence_pilot_public/HEATMAP_COMPETITION_ASSESSMENT.md) describes a qualified provisional score that becomes abstention if the disputed target-user interpretation is rejected; it is not a human-approved label. A [representative GPT-OSS attempt](../../fine_tuning/evidence_pilot_public/REPRESENTATIVE_GPT_OSS_PILOT.md) stopped after a local network error: one request attempted, no response or validated judgment, and an uncertain reservation. Do not infer provider billing or retry eligibility from this observation.
