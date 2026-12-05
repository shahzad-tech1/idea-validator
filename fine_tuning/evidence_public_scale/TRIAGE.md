# Public evidence triage and separate draft

The machine-readable [assessment](assessment.jsonl) assigns a disposition to
all 453 observations. It is a conservative provenance and relevance screen,
not a claim that every comment or README was individually reviewed for meaning.
The four selected README passages were individually checked against their
corresponding idea and archived bytes. They describe existing alternatives;
they do not establish user demand, comparative performance, feasibility or
other scores. The other 91 archived README observations require individual
semantic review. The 300 forum comments and 58 structured metadata records
also need recoverable source bodies and individual relevance review.

The official dataset command was extended with an optional `--public-evidence`
switch. It verifies the README archive, binds selected passages to the original
rows and archives, reruns the existing rule scorer, clears review status on
changed rows and checks split independence. Run it only with an empty output
directory:

```powershell
python -m fine_tuning.prepare_dataset --public-evidence --output-dir fine_tuning/data/another-public-draft
python -m fine_tuning.audit_dataset --data-dir fine_tuning/data/another-public-draft --output fine_tuning/data/another-public-draft/audit.json
```

The resulting `fine_tuning/data/t06-public-evidence-draft` has 360 train,
30 validation and 60 test rows; four train inputs changed. Validation and test
are byte-identical to the original draft. All selected outputs remain
abstentions with zero confidence; no new human reviews or scoring labels were
created. The audit reports no mechanical issues. Lexical and source-identity
checks do not establish semantic independence from held-out or verdict-tuning
material; the dataset remains a draft and is not ready for training.

## YC leads

The original collector recorded 100 YC page 404s and obtained no YC
observations. A public search on 2026-12-04 located YC's
[Wevorce jobs page](https://www.ycombinator.com/companies/wevorce/jobs),
[LegalTech directory](https://www.ycombinator.com/companies/industry/LegalTech),
and [founder interview](https://www.ycombinator.com/blog/founder-stories-michelle-crosby-wevorce-yc-w13).
These are possible leads for the Wevorce train idea, not newly archived or
integrated evidence. Search indexing is not a captured original response, and
the pages need direct permitted retrieval, body archiving, source-specific
relevance review and split-overlap checks before use. No access restriction was
bypassed and the earlier 404s do not establish that these alternative pages
are accessible to the collector.
