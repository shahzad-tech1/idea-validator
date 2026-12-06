# YC directory corrections

The collector archived one public YC OSS directory response and its receipt.
Robots returned 404; requests used the existing user agent, M5 host/rate gate,
no redirects, a 20-second timeout and a 20 MB limit. The directory contains
all 100 originally failed YC targets. It is the same upstream listing used to
construct the ideas, not independent corroboration. The response is a later
snapshot, not proof of the earlier response. Directory descriptions are source
claims, not evidence of demand, quality, outcomes or feasibility.

The separate `t06-public-yc-context-corrected-v2` dataset builds on the prior
`t06-public-hn-context-corrected-v2-final` dataset and replaces constructed source
quotes for 34 selected cases with complete matching directory fields, attributes
them to the actual directory request, and regenerates local rule scores. The
selection ledger identifies the exact company record and field in the archived
JSON; JSON escapes are decoded when comparing field values. It does not certify
company claims or human-reviewed scores. The other 66 targets remain unchanged.
Each corrected evidence ID binds the archive digest, record ID, field and quote;
the ledger maps it to the original evidence ID. These are source verification
and corrections, not richer evidence.
The v2 dataset supersedes the earlier `t06-public-yc-context-corrected`
draft, which used a stale context-corrected source and omitted the later
culture correction. The earlier dataset and `selection.jsonl` are retained as
historical artifacts; the v2 selection is in `selection-v2.jsonl`.
Held-out file hashes, company URL separation, and the dataset split validator
are checked; semantic or cross-site leakage cannot be ruled out.

Run `python fine_tuning/evidence_public_scale/yc_alternative/verify.py` to
verify the archive, selections, generated rows, and frozen split hashes offline.

## Expanded v3 corrections

`t06-public-yc-context-corrected-v3` builds on YC v2. It reviews all 66
remaining YC targets and adds 54 source corrections using exact passages in
the same archived directory record, including passages from longer descriptions.
Twelve are excluded with individual reasons in `assessment-v3.jsonl`.
Passages can be fragments and are attributed to the directory; they are
historical source claims, not independent evidence or proof that the product
performs as described. Some descriptions supply context beyond the original
truncated idea and do not validate every claim in the idea. IDs bind archive
hash, record ID, field, and exact quote; the ledger links original IDs. The
prior dataset and ledgers remain intact. No network calls were made for v3.

Run `python fine_tuning/evidence_public_scale/yc_alternative/verify_v3.py` for
archive, passage, identity, score, unchanged-row and split checks. The audit
result is `audit-v3.json`; semantic review remains necessary.

## Context-corrected v4

`t06-public-yc-context-corrected-v4` supersedes v3. It replaces four v3
passages with exact, fuller archived context for Wevorce, Gusto, LiftIgniter,
and LeadGenius, with newly content-bound IDs. The source's Chute description
begins with the malformed name `hute`; the v3 passage is excluded and that
row is restored to its v2 state. The restored original quote remains
unverified; it is not a source correction. Thus v4 contains 87 corrected YC
rows and 13 without a verified correction. Directory claims remain unverified
as factual outcomes, including promotional statements in longer passages.

`context-assessment-v4.jsonl` records the decisions and original and new IDs;
run `python fine_tuning/evidence_public_scale/yc_alternative/verify_v4.py` for
the archive, lineage, heldout, evidence ID, score, and unchanged-row checks.
The earlier datasets and ledgers are preserved. `audit-v4.json` records the
mechanical audit.
