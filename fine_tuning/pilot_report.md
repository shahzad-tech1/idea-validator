# T06 hosted pilot inspection

Inspect a hosted labeler's existing journal offline, even if the run stopped before
materialization. Use the **original source dataset for that journal**, not its
output or a later chained dataset. The report verifies all three source split
hashes and matches each numbered request to the corresponding rule-teacher row.
It never calls a provider, generates labels, records reviews, or changes a dataset.

```powershell
python -m fine_tuning.pilot_report --data-dir PATH/TO/ORIGINAL-DATA --run-dir PATH/TO/JOURNAL --output pilot-report.json
```

Omit `--output` to print JSON to stdout. An output file must not already exist.
The report contains example IDs, response hashes and diagnostic errors; handle it
and the underlying journal according to the sensitivity of their contents.

- Counts distinguish recorded responses, reservations without responses (outcome
  uncertain), and targets not requested. Orphan responses, unexpected numbered
  JSON files, and mismatched source hashes cause an error. Do not use this report
  to decide whether to retry an uncertain request.
- Per-response and aggregate validity cover strict JSON in the envelope and answer,
  schema validation, and the labeler's acceptance checks. A check marked null was
  not reached. Errors include the example and journal index. Validity is not quality.
- Grounding findings cover unknown evidence IDs, positive confidence with no
  citations, and inconsistent zero-confidence scores. They do not determine whether
  a citation actually supports a reason. Review the complete answer and evidence
  using `fine_tuning/HUMAN_REVIEW.md` and the review export workflow.
- Confidence statistics, abstentions (zero score and confidence with no citations),
  per-dimension score frequencies, distinct parsed answers and score vectors, and
  input evidence source counts use schema-valid responses only, including responses
  that failed another labeler check. Score counts are per dimension, source counts
  per evidence item; they are descriptive, not quality or representativeness metrics.
  Confidence is model-reported and not necessarily calibrated.
- Token totals sum only valid nonnegative integer `usage.prompt_tokens`,
  `usage.completion_tokens`, and `usage.total_tokens` fields independently, with
  the number of responses recording each field. A null sum means no values were
  recorded. A response's nonnegative numeric `usage.cost` is reported individually,
  alongside its `usage.currency` if present; no currency or missing cost is assumed,
  no price is inferred, and costs are not combined across providers or currencies.
  Invalid or missing response envelopes and uncertain requests may have incurred
  usage that cannot be observed here. Provider records are not independently verified.

The report is diagnostic, not a human review, rubric approval, training gate, or
proof that a model response is grounded. Retain the journal and follow the existing
labeler and review procedures for reconciliation and review.
