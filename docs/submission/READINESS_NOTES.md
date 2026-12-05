# Submission readiness notes

This is a snapshot of the repository evidence, not a claim of submission
completion. The source report and PDF are [PROJECT_REPORT.md](PROJECT_REPORT.md)
and [PROJECT_REPORT.pdf](PROJECT_REPORT.pdf); the 21-item caption inventory is
in [the reports index](../reports/README.md). The report contains the eight
required headings, but section coverage and factual accuracy still require a
human cross-check against current evidence. Re-export from the Markdown source
after verified changes and check the ten-page limit excluding the screenshot
appendix. Use `python docs/submission/build_report_pdf.py`: the older
`scripts/docs/build_report.py` uses hard-coded historical text and would overwrite
the current PDF with stale content.

- Collect and caption actual required screenshots; the inventory currently
  marks its entries pending. Reconcile any newer evidence in the individual
  reports before changing a status.
- Verify the contribution table against git history and obtain both real student
  signatures. Review the AI usage log and ADRs for completeness and accuracy.
- Update the report with genuine KB counts and retrieval evidence, reviewed
  training data, actual base/tuned/hosted comparisons including a failure case,
  and measured platform results when available. Clearly label fixture results.
- Verify live CI/CD, deployment, networking and UI claims against actual evidence;
  identify partial integrations and remaining limitations in the report.
- Reconcile the source and PDF with the current project and rerun
  `python scripts/docs/audit_submission.py` in an environment with PyMuPDF.
  The script only checks eight headings, 21 inventory rows and the PDF page
  limit; it does not verify screenshots, signatures, report accuracy or PDF
  freshness.

Use the [worksheet guide](HUMAN_REVIEW_WORKSHEET_GUIDE.md) to conduct genuine review; worksheet exports are not decisions. The historical S03 and S04 captures exist, but the inventory remains pending for the required acceptance evidence.

The six individual [rubric extracts](../../rubrics/) reproduce the checks and
worked anchors of the combined policy. The existing approval record refers to
the exact combined file, not to independent approvals of the extracts or all
possible uses. See [local GPU training notes](../../fine_tuning/LOCAL_GPU_TRAINING.md)
for the remaining training prerequisites.
