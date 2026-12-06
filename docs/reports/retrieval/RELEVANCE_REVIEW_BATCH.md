# Independent relevance review batch

This batch is derived from `six-idea-results.json`. It contains the retrieved
items for all six evaluation cases and intentionally has no labels or scores.
Reviewers should copy each `completed.results` item into a review sheet and
assign exactly one label:

- `relevant`: directly supports the queried problem/opportunity.
- `context`: related background but does not directly support the query.
- `irrelevant`: does not support the query.
- `unclear`: insufficient text to decide; exclude from precision denominators.

For each item, record `case`, rank, `evidence_id`, `source`, `url`, label,
rationale, and reviewer ID. Use the same frozen batch for all reviewers. Do
not infer labels from semantic similarity, source reputation, or whether the
idea sounds commercially attractive.

## Measurement protocol

For each case, calculate separately:

```text
precision@k = relevant items among ranks 1..k / (relevant + irrelevant + context items among ranks 1..k)
```

Exclude `unclear` items from the denominator and report the excluded count.
Report macro-average precision@5 and precision@10 across the six cases, plus
per-case values and agreement between at least two independent reviewers.
If a case has fewer than five or ten assessable items, report `not available`
rather than padding or fabricating results.

The frozen candidate records are in `six-idea-results.json`; the existing
artifact records six domains: student teams, team password management,
commercial rooftop solar faults, remote diabetes monitoring, bank fraud
detection, and the unsupported quantum-whale query. The current artifact is a
review queue, not a labeled evaluation, and no precision claim is made here.
