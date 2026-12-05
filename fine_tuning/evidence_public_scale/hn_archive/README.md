# Hacker News archive attempt

The existing 300 comment observations link to 100 original thread endpoints.
On 2026-12-04, the new archive collector attempted the required robots.txt
request through the M5 gate. The sandbox socket policy returned Windows error
10013 before an HTTP response; the [receipt](attempts.jsonl) preserves that
failure. The user then authorized a network-enabled retry. That retry checked
robots and archived all 100 thread responses. All 300 comment IDs, normalized
texts, authors and publication times matched the earlier observations. A match
does not establish identity, truth or relevance of a comment's claims.

The earlier [triage](unverified_triage.jsonl) contains one record per existing
comment and predates the successful re-fetch. It compares words in each prior
observation and linked idea: 47 have at least
two overlapping non-stopword terms and 253 do not. These are search leads,
not judgments of relevance or evidence of authenticity; a missed lexical
match does not imply irrelevance. Original comment text was cleaned and may be
truncated; full responses from the new run are now archived separately.

The later [assessment](assessment.jsonl) records 15 selected passages and 285
not selected. The latter are not individually adjudicated as irrelevant. Each
selected passage occurs in both the old normalized observation and the newly
archived comment after HTML entity decoding, and is linked to its source and
receipt. They are individual self-reports, opinions or questions, not verified
facts or population-level demand. The new official-pipeline draft is
`fine_tuning/data/t06-public-hn-evidence`; it retains 84 previously selected
README excerpts and adds the 15 comments to train rows only. Validation and
test remain byte-identical. Outputs remain unreviewed rule-scorer abstentions.

A subsequent agent review inspected the remaining 285 comments against their
linked ideas and recorded a broad relevance category for each in
[relevance_review.jsonl](relevance_review.jsonl). The categories describe the
comment's character, such as a question, personal report or product feedback;
they are not human attestations or independent verification of claims. Of the
285, 18 further excerpts were selected and 267 remain outside the dataset.
Together with the earlier 15, the separate
`fine_tuning/data/t06-public-hn-reviewed-final` draft contains 33 HN passages.
Its validation and test files are unchanged and the rule outputs still abstain.

The [corrected review ledger](relevance_review_context_corrected_v2.jsonl)
supersedes both [the original review ledger](relevance_review.jsonl) and the
[first context correction](relevance_review_context_corrected.jsonl). It
restores surrounding context to the 18 selected excerpts, including that the
company-culture idea was a separate site the commenter considered building,
and removes the stale prior nonselection reason. Excerpts are checked against
the archived comments after HTML tags are removed, entities decoded, and
whitespace collapsed. The current separate dataset is
`fine_tuning/data/t06-public-hn-context-corrected-v2-final`; its manifest binds
the corrected ledger and integration code by SHA-256. It retains 33 HN
passages, and its validation and test files remain unchanged. The previous
ledgers and datasets remain historical artifacts, not the current correction.
Rebuild with `python -m fine_tuning.prepare_dataset --public-evidence-hn-reviewed
--output-dir <empty-directory>`.

The resumable collector archives raw responses by SHA-256 and records HTTP
status, headers, source IDs and normalized comparison results. It requires
robots permission, enforces the M5 per-domain gate and 2.2-second pacing, limits
response sizes, and stops on failure. A recorded 403 or 429 blocks later calls.
It verifies thread and top-level comment identity, normalized prior text,
author and publication time; a normalized match is not raw verbatim HTML.
Semantic relevance, source truth and cross-split overlap still require review.

`python -m fine_tuning.evidence_public_scale.archive_hn --verify` checks the
archived bodies offline. To build another draft, use `python -m
fine_tuning.prepare_dataset --public-evidence-hn --output-dir <empty-directory>`.
The collector does not automatically promote comments or generate labels.
