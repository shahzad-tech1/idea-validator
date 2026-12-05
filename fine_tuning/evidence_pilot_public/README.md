# Pilot source verification

The three requests are isolated adaptations of train examples; no frozen split,
rubric, label, review, or journal was changed. They contain 11 short excerpts
from archived public source responses, with the original evidence IDs retained
and their prior constructed quotes replaced by narrower source text. Idea text
and profiles remain exactly as in train, including pre-existing encoding errors.
The source manifest is `input_sources.jsonl`; `archive/receipts.json` records
HTTP status, response headers, retrieval time, byte count and SHA-256. Bodies
are content-addressed in `archive/bodies`. AudioKit's README was copied from
the earlier public-scale archive, with its original receipt preserved in the
source manifest. GitHub API robots returned 403, so no API responses were
collected from that host. The requested Leaflet catalog file returned 404 and
was removed. AudioKit's separate documentation claim was removed because its
response was not archived. Source descriptions are publisher claims; forum
comments are individual self-reports.

The Hacker News archive's JSON contains replacement characters in the title and
one comment; only intact fragments are quoted. The original title and its
meaning were also inspected on the public parent page, but that inspection is
not represented as archived bytes. The original heatmap and AudioKit evidence
were constructed descriptions, not verbatim quotes; their sources were checked
and they were replaced by narrower archived text. No claim is made that the
old constructed quote itself occurs verbatim. The two cited comments are
verified against their individual item IDs in the archived thread.

| Request | Source verification | Downstream readiness |
| --- | --- | --- |
| heatmap | Original source and two additional excerpts archived | Prepared with explicitly enabled evidence corrections. |
| audiokit | Original source and two additional excerpts archived | Prepared with explicitly enabled evidence corrections. |
| openapi | Original thread, two comments and two project excerpts archived | Prepared with explicitly enabled evidence corrections. |

`prepare_enriched_source` normally requires original evidence to remain
unchanged. The explicit `--allow-evidence-corrections` option permits these
verified corrections while preserving the original idea and rubric; it does not
itself prove source truth or relevance. The separate `source-pilot` dataset
contains all three corrected inputs, with validation and test unchanged.
Semantic overlap with held-out and verdict-tuning data still needs review. The
canonical URL checks cover train/validation/test source identities, including
GitHub subpages, but do not prove semantic independence or follow redirects.
These sources do not by themselves establish calibrated scores, demand,
feasibility, safety or learning outcomes. No live model call is authorized by
this document.

Run `python -m fine_tuning.evidence_pilot_public.build_verified` and
`python -m pytest -q fine_tuning/evidence_pilot_public/test_pilot_inputs.py`.
Verification reconstructs requests from the frozen train inputs and source
specifications, checks archive bytes and excerpt membership, checks comment
IDs, checks split manifest hashes and canonical held-out URLs, and validates
request schemas. `collect_sources.py` documents the bounded collection method;
it obeys robots, blocks redirects and stops using a host after 403 or 429.

`evidence.jsonl` is an older, separate four-example observation ledger, not
input to these requests and not covered by this source-byte verification.
`dimension-dry-run.json` is a historical estimate for earlier request hashes;
it does not describe the current requests and must not be used as their estimate.
