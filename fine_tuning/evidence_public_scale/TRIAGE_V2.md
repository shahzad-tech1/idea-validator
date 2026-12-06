# Expanded README evidence screen

The [v2 decisions](readme_assessment_v2.jsonl) record the idea, source URL,
archive hash, exact-match result, disposition, and selected passage where
applicable for all 95 archived README observations. An exact-token screen was
applied to every candidate; passages selected by that screen were inspected,
and additional passages with different wording were selected directly against
the actual source text. This is not human attestation or a claim that every
possible passage has been exhaustively interpreted. Eighty-four excerpts were
selected and checked against both the original observation and archived bytes;
11 remain unselected pending further source-specific review. A source-written
description only establishes what the source says about the named project, not
the truth of its claims or a competitive advantage.

The other 358 observations have their prior receipt and source-identity checks,
but their original response bodies were not retained. Their prior dispositions
remain in [assessment.jsonl](assessment.jsonl); they have not been promoted to
verified quotations or individually adjudicated for relevance. No forum comment
or metadata observation was integrated.

Generate a new draft with `python -m fine_tuning.prepare_dataset
--public-evidence-v2 --output-dir <empty-directory>`. The generated
`fine_tuning/data/t06-public-evidence-v2` contains 84 changed train rows;
validation and test are byte-identical to the prior dataset. The rule scorer
was rerun, produces abstentions, and does not supply assessed labels. Semantic
cross-site and verdict-tuning overlap cannot be ruled out mechanically.

## YC access

The public search service opened the [YC robots policy](https://www.ycombinator.com/robots.txt),
the [Wevorce founder interview](https://www.ycombinator.com/blog/founder-stories-michelle-crosby-wevorce-yc-w13),
and the [Wevorce jobs page](https://www.ycombinator.com/companies/wevorce/jobs)
on 2026-12-04. The policy permits the specific paths. A direct collector
request for robots.txt failed locally with Windows socket permission error
10013 before any page request; no source bytes or HTTP receipt were captured.
The search service supplies rendered, previously crawled text, not independently
archived response bytes, so these pages remain leads and were not integrated.
The original collection had 100 YC 404 failures. No restriction was bypassed.
