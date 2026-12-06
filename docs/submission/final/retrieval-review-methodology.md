# Retrieval review methodology

Evaluate only the `completed.results` arrays in the original frozen artifact. Ranks are one-based array positions. Original and conservative variants are not labeled here. No retrieval services are called; no reranking or adjudication occurs.

Evidence IDs must match the complete returned set for each reviewer. Case, rank, reviewer, quote, source and URL are validated. Unknown IDs, omitted labels, duplicate JSON keys, invalid labels and changed evidence fail evaluation. The only opt-in quote exception is Shahzad's passwords rank 2 ellipsis mojibake; both exact strings are recorded in the JSON. The frozen evidence and submitted labels are never altered.

Labels are nominal categories: relevant, context, irrelevant. Only relevant counts as a precision hit. Raw agreement compares all three categories. Cohen's kappa is (observed agreement - expected agreement) / (1 - expected agreement), with expected agreement from reviewer category marginals. Undefined ratios are JSON null.

Strict P@k = relevant returned items in ranks 1..k / k. Unfilled retrieval ranks are nonrelevant, whereas missing annotations are errors. Macro strict P@k averages all six queries, including zero-hit queries; its denominator is 6*k. Conditional available-returned precision divides by min(k, returned count), and is not P@k. Its micro aggregate pools returned items; its macro aggregate averages only queries with returned items. Zero-hit conditional precision is undefined and excluded only from that conditional macro average. Exported HTML metrics are ignored.

Shahzad confirmed after seeing an assistant-generated draft. This was not blinded independent review, despite the export's annotation_type wording. Ali's blinding is not established. Agreement is descriptive consistency on this small frozen sample, not evidence of strictly independent assessment or population retrieval quality.

Computed: 19/20 labels agree; raw agreement 0.950000; expected chance agreement 0.515000; Cohen's kappa 0.896907.

| Reviewer | Strict P@5 (all queries) | Strict P@10 (all queries) | Conditional micro @5 | Conditional micro @10 | Conditional macro @5 | Conditional macro @10 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| reviewer-ali | 0.133333 | 0.083333 | 0.285714 | 0.250000 | 0.350000 | 0.333333 |
| shahzad | 0.100000 | 0.066667 | 0.214286 | 0.200000 | 0.300000 | 0.305556 |

Zero-hit cases: solar, unsupported. Each contributes 0 to strict P@5 and P@10. Per-query numerators and denominators are in the JSON.

Unresolved: health rank 5 (`90c7ecece93dd84ead4c0fa8#e17862d8c7b31dc0`): reviewer-ali = relevant; shahzad = context. Frozen quote: 'Implantable device could save diabetes patients from dangerously low blood sugar'. No consensus label is assigned.

Reproduce from the repository root (Python standard library only):

```powershell
python eval/review_labels.py --frozen "docs/reports/retrieval/six-idea-results.json" --ali "C:/Users/progr/Downloads/retrieval-review (1).json" --shahzad "C:/Users/progr/Downloads/retrieval-review-shahzad.json" --output "docs/submission/final/retrieval-review-results.json" --methodology "docs/submission/final/retrieval-review-methodology.md" --allow-known-quote-encoding
```

Input paths and SHA-256 digests in the JSON identify the exact source bytes. Outputs omit timestamps and are deterministic for identical inputs and arguments. The two review exports remain external inputs and must be available at the supplied paths.
