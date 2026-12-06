# Retrieval evaluation queue

This directory is a labelling queue, not a completed evaluation. The 25 rows in
`queries.csv` are Codex-drafted candidates based on niches present in the KB.

For each row, a student must edit, replace, or approve the query. Set `author`
to the student's name and set `authored_by_human` to `yes` only after the query
is genuinely hand-written or reviewed by that student. Only rows marked
`authored_by_human=yes` count toward the assignment's 20-query requirement.

Run the queue with:

```powershell
python eval/retrieval/run_queue.py
```

The script writes ranked rows per query and mode where available. The
`human_label` field in `label_queue.csv` is intentionally blank. A human
labeller may enter `2` (relevant), `1` (partial), or `0` (not relevant), plus
their name and date. `ai_suggested_label` and its rationale are separate,
optional fields and must never be copied into `human_label`.

For independent review, use `manual_label_queue.csv`. It contains the same
evidence rows and blank human fields but intentionally omits all AI-label
columns, so recommended labels cannot influence the reviewer interface.

Score only after at least 20 queries have human authorship and human result
labels:

```powershell
python eval/retrieval/score_labels.py --queries eval/retrieval/queries.csv --labels eval/retrieval/label_queue.csv
```

Recall is relative to relevant items in each query's labelled pooled results,
not to an unobserved universe of documents; the metrics file states this
pooling limitation.
