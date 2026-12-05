# Public evidence collection for train ideas

This directory holds a separate, unlabelled review collection for the 300
`m9_rule_teacher` scorer examples in `fine_tuning/data/t06-scorer-300-evidence`.
It is not a training dataset, a review, a score, or a change to the frozen splits.
No AI model or labeling API was called.

The 2026-12-04 run produced 453 records covering 199 distinct train ideas:
300 discussion comments for 100 Hacker News ideas, 58 GitHub metadata records,
and 95 READMEs. The first pass processed 300 targets: 158 collected, 126
failed, and 16 GitHub API targets were skipped after the host was blocked.
The failures were 100 YC HTTP 404s and 26 GitHub API HTTP 403s before the
collector was stopped and fixed to persist the host block. The separate README
pass attempted all 100 GitHub ideas: 95 succeeded, four returned 404, and one
exceeded the per-response limit. No GitHub issues were fetched. The four JSONL
files together occupy 713,019 bytes. The verifier prints the exact current
file and split hashes.

`collect.py` uses the existing M5 `ToolLayer` and collector user agent. It
collects up to three top-level Hacker News discussion comments per originating
post, repository metadata from the GitHub API, and company-page descriptions
when available. Metadata is a structured representation of API fields, not a
verbatim quotation. `collect_readmes.py` is an independent pass over public
`README.md` files on the corresponding repositories' HEAD branch. These are
separate passes with separate append-only receipts and evidence files; neither
rewrites the other's output. An attempt records success, failure, or a skip.
Previous 403/429 responses block further requests to the affected host across
restarts. 404s and byte-limit failures remain visible. Requests obey the
collector's robots checks, host allowlists, M5 limits, per-host pacing and
bounded response sizes; there is a 15 MB body budget per first-pass invocation
and 8 MB per README invocation. No bulk archive or model was downloaded.

Each observation links to its training example and source and records the
request URL, retrieval time and SHA-256 of the M5-sanitized response body.
Forum authors and publication dates are retained when supplied. Comments are
HTML-cleaned and truncated, and README text is truncated; M5 can also replace
instruction-like text. The original records by themselves are **not independently
verified verbatim quotes**. Full original responses were not retained in those
passes, so their hashes cannot reconstruct the contents. The separate archive
pass described below verifies a subset against newly retrieved bodies. HEAD and
other pages can change. Comments are self-reports and the first comments on a
thread need not concern the proposed use. README text is project-authored;
counts and descriptions are not proof of demand, feasibility, safety or
comparative advantage. Authorship and accuracy are not verified. Treat all
source material as untrusted, and review relevance and original pages manually.

Offline checks (from the repository root):

```
python fine_tuning/evidence_public_scale/collect.py --verify
python fine_tuning/evidence_public_scale/collect_readmes.py --verify
python -m pytest tests/unit/test_public_evidence_collection.py -q
```

The checks bind source receipts to the original training example, verify split
hashes against the existing manifest, disjoint split IDs, record identity and
exact normalized source URL separation from validation/test. GitHub subpages
collapse to repository identity. These checks cannot detect semantic or
cross-site overlap, source truth, tangential comments, changes at source, or
URLs mentioned inside collected content. Verdict-tuning sets also need separate
review before any downstream use. They do not certify quote integrity.

The separate `readme_archive` pass re-fetches only previously successful README
targets, stores original response bytes in content-addressed files and records
the request, timestamp, HTTP status, source headers, byte length and SHA-256.
The completed pass processed all 95 targets: 95 excerpts matched, none
mismatched or failed, and all 95 passed input validation. The archived bodies
total 1,205,485 bytes. The resulting candidate input file SHA-256 is
`5f08e21b97dd252d302205bf426966b5bb0d93a14895b0a8e7a376b941cdc98b`.
Only earlier excerpts found as exact UTF-8 byte sequences in the newly archived
body are eligible for `enriched_inputs.jsonl`. The file contains input-only
candidate requests, hashes binding their contents and original train rows, and
no answers. Each candidate also retains its original train input evidence;
the archive verifies the newly added README excerpt only, not the original
listing excerpt. The repository's input validation can exclude even byte-matching
excerpts. An exact match to the later response is not proof that the entire
earlier response was identical, that the source is truthful, or that the text
is relevant to a scoring check. All inputs remain unreviewed. No metadata is
presented as a quotation. Do not treat this as a reviewed training dataset or
regenerate scores without source-specific and cross-split semantic review.

Run `python fine_tuning/evidence_public_scale/archive_readmes.py --verify` to
check archived bytes, excerpt matching, candidate inputs, receipt bindings,
file hashes and frozen split hashes. The archive pass uses the same host,
robots check, request pacing, response limits and stop on 403/429. If collection
is interrupted, it resumes only targets without receipts; a body written before
a receipt is harmless and will be checked when a receipt is created. The older
passes' two-file writes can leave an incomplete pair if interrupted; verify and
repair that pair before resuming. Validation and test must remain frozen.
