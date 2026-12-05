# Proposed Together AI pilot

The source-balanced training pilot selects 10 rows: currently four GitHub,
three Hacker News and three YC records. Source or excerpt length is not proof
of evidentiary strength, and these short metadata excerpts cannot guarantee
coverage of every scoring dimension. Inspect the pilot and augment genuine
evidence before scaling if needed. The model alias is not a pinned snapshot.

Dry run (no API calls or approval needed):

```powershell
python -m fine_tuning.hosted_labeler --provider together --data-dir fine_tuning/data/t06-scorer-300-evidence --output-dir fine_tuning/pilot-labeled --run-dir fine_tuning/pilot-journal --rubric rubrics/rubric-v1-proposed.md --model Qwen/Qwen3.5-9B --model-version Qwen/Qwen3.5-9B --split train --pilot --batch-size 10 --token-budget 1000000 --max-output-tokens 2048
```

Only after real rubric approval (see [human review](HUMAN_REVIEW.md#record-a-rubric-decision))
and explicit authorization for paid pilot calls, securely set `TOGETHER_API_KEY`
and run:

```powershell
python -m fine_tuning.hosted_labeler --provider together --data-dir fine_tuning/data/t06-scorer-300-evidence --output-dir fine_tuning/pilot-labeled --run-dir fine_tuning/pilot-journal --rubric rubrics/rubric-v1-proposed.md --rubric-approval PATH_TO_REAL_APPROVAL.json --model Qwen/Qwen3.5-9B --model-version Qwen/Qwen3.5-9B --split train --pilot --batch-size 10 --token-budget 1000000 --max-output-tokens 2048 --live
```

Check `complete` in the result. If false, resume with the same command and
journal; stop and investigate errors or an exhausted budget. Do not rerun after
completion: the output directory already exists. Follow the uncertain-request,
lock and partial-output recovery instructions in [hosted_labeler.md](hosted_labeler.md).
Inspect the journal even if incomplete; export a review packet only once the
complete output exists. Choose new report and packet filenames on each export:

```powershell
python -m fine_tuning.pilot_report --data-dir fine_tuning/data/t06-scorer-300-evidence --run-dir fine_tuning/pilot-journal --output pilot-report.json
python -m fine_tuning.export_reviews --data-dir fine_tuning/pilot-labeled --reviews PATH_TO_PILOT_REVIEWS.jsonl --rubric rubrics/rubric-v1-proposed.md --split train --hosted-only --format markdown --output pilot-review.md
```

The report uses recorded usage; optional price arguments are estimates and must
reflect the applicable rates. The reviews path can initially be nonexistent; it
does not create decisions. Follow [human review](HUMAN_REVIEW.md) to record actual
decisions, then export again under a new name to inspect their state.
Stop after the pilot: inspect invalid JSON, unsupported or irrelevant citations,
confidence-policy failures, abstention and score distributions, and actual
provider usage and charges. No score diversity, widespread abstention, or
unsubstantiated scores warrant reviewing the evidence and rubric before scaling.
The report checks citation membership, not whether the source supports a claim.
The completed pilot review export includes the ten `hosted_draft` rows. After reviewing the pilot, use
`fine_tuning/pilot-labeled` as the source for a new train labeling journal and
output without `--pilot`: only the 290 remaining rule-teacher rows are sent.
Chain separate validation and test labeling runs, preserving split membership.
Never restart a completed pilot using the original source and a fresh journal.

After the pilot has been reviewed and the full run is explicitly authorized,
run each stage separately. Resume an incomplete stage unchanged until it reports
`complete: true`; only then start the next stage. Stop on errors or budget
exhaustion and reconcile the journal before proceeding. Do not rerun a completed
stage. The
validation step is optional; if skipped, use `hosted-train-labeled` as the test
run's `--data-dir` instead of `hosted-validation-labeled`.

```powershell
$t06Common = @('--provider','together','--rubric','rubrics/rubric-v1-proposed.md','--rubric-approval','PATH_TO_REAL_APPROVAL.json','--model','Qwen/Qwen3.5-9B','--model-version','Qwen/Qwen3.5-9B','--batch-size','20','--token-budget','5000000','--max-output-tokens','2048','--live')
python -m fine_tuning.hosted_labeler @t06Common --data-dir fine_tuning/pilot-labeled --output-dir fine_tuning/hosted-train-labeled --run-dir fine_tuning/hosted-train-journal --split train
```

After training completes, optionally label validation:

```powershell
python -m fine_tuning.hosted_labeler @t06Common --data-dir fine_tuning/hosted-train-labeled --output-dir fine_tuning/hosted-validation-labeled --run-dir fine_tuning/hosted-validation-journal --split validation
```

After the preceding chosen stage completes, label test:

```powershell
python -m fine_tuning.hosted_labeler @t06Common --data-dir fine_tuning/hosted-validation-labeled --output-dir fine_tuning/hosted-all-labeled --run-dir fine_tuning/hosted-test-journal --split test
```

If you create genuine review records before chaining further outputs, carry the
separate reviews file forward; do not transfer approvals to changed content.

For tokenizer-based estimates, install `tokenizers` and download Qwen's published
`tokenizer.json`, then append `--tokenizer PATH` to a dry run. The estimate uses
assumed chat framing and reports schema tokens separately; provider-side
formatting and billing may differ. Output is a maximum, not a measured forecast.
