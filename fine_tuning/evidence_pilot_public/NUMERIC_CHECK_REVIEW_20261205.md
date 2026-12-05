# Archived evidence: demand and competition check review

This is an independent draft assessment of individual numbered checks against
the existing archives, not a human review decision or training label. The policy
is `rubrics/rubric-v1-proposed.md`, SHA-256
`54f3f77464c66fd292916d8466c926b87d669332d46559d74b3e52a69f66cb73`,
matching the existing approval record. The checks below are ordinal rubric
checks, not estimates of market size or prevalence. Source quotations are
excerpts of the archived, decoded or whitespace-normalized text; forum reports
and README descriptions are claims by their authors.

## Demand: OpenAPI authentication documentation

Training example `a93404eb4d8c1b2c265d22dd`: an alternative browser extension
generating an API specification. Scope: documentation of authentication
headers/calls when discovering APIs. Evidence and IDs are from
`openapi-auth-independent.request.json` and the archived HN thread.

| Check | Assessment | Explicit source quote and rationale |
| --- | --- | --- |
| 1 `target_reports_problem` | Supported | `verified-openapi-auth`, [HN 38012423](https://news.ycombinator.com/item?id=38012423): “I wish this would document the auth headers.” This is a user's expressed need in the relevant tool discussion. |
| 4 `workaround_spend` | Supported | `verified-openapi-auth-workaround`, [HN 38013617](https://news.ycombinator.com/item?id=38013617): “scraping these separately is just unnecessary extra time”. The commenter explicitly reports time spent separately scraping persistent keys; no duration is measured. |

Checks 2 and 5 are unknown: weekly recurrence and a measurable commitment
are not established. Check 3 is unknown under a strict independence standard:
the workaround commenter seconds others, and `hn-38612627-e32839af5e60f0f7`
refers to the earlier HN post, so independent experience is not established.
The latter comment also says authentication support was subsequently added;
these historical reports do not establish current unmet demand. Two checks
assessed: **abstain**. The interface uses score 0, confidence 0 and no score
citations as placeholders, not a finding of zero demand.

## Demand: Bose battery visibility

Training example `97f9d81e1e758a7a448b47d8`: an alternative Mac menu-bar
controller for Bose headphones. Scope: visibility of battery level while using
headphones with a Mac. IDs and normalized excerpts are from
`bose-demand-v4-content-bound.request.json` and its content-bound ledger.

| Check | Assessment | Explicit source quote and rationale |
| --- | --- | --- |
| 1 `target_reports_problem` | Supported | `hn-archive-2db8ff14ca9016c7da845303d85808da41fb21c5372943d311103ee7d67077c1`, [HN 27034961](https://news.ycombinator.com/item?id=27034961): “because I didn't have visibility on the battery level they would die on me during focused work or meetings”. The creator reports the scoped problem personally. |
| 5 `user_commitment` | Supported, qualified | Same ID and source: “dump Bluetooth logs from Android to Wireshark” and “I was able to call the native Objective-C api's from Python”. The reported concrete development work, together with `hn-archive-8917ef1f46be73fcce4bd6b0e9085b1931fb0e6a7d22e00e0f8d4d9aaac36f0a`, [HN 27037658](https://news.ycombinator.com/item?id=27037658): “It's neat that it shows the Bose devices' battery level.”, supports a completed effort addressing battery visibility. This relies on self-report and discussion, not an independent software test. |

Checks 2 and 3 are unknown: recurrence frequency and a second independent
report of this same end-user problem are not shown. Check 4 is unknown: the
creator describes a possible voice-assistant workaround but does not clearly
say they used it or spent time doing so. Two checks assessed: **abstain**;
score 0, confidence 0 and no score citations are interface placeholders.

## Competition: browser Canvas heatmaps

Training example `e6ab602318dcb5e7ecac69b1`: an alternative to heatmap.js.
Scope: browser-based two-dimensional point-density Canvas heatmaps; four
named project READMEs were reviewed as documented in
`HEATMAP_COMPETITION_ASSESSMENT.md`, retrieved 2026-12-05. The review compares
documented fit, not measured performance or a complete market census.

| Check | Assessment | Explicit source quote and rationale |
| --- | --- | --- |
| 1 `two_alternatives_assessed` | Supported | `heatmap-review-e736818a17e3f997`, [simpleheat](https://github.com/mourner/simpleheat): “A super-tiny JavaScript library for drawing heatmaps with Canvas.” `heatmap-review-5946ad268c92a86f`, [heatmap2d](https://github.com/vasturiano/heatmap2d): “A web component to represent a set of 2-dimensional data points as a density heatmap in a canvas.” The cited bounded review assesses these distinct libraries against the specified use. |
| 2 `at_most_two_alternatives` | Contradicted | The two sources above and `heatmap-review-93bf8e679b518598`, [heatmap.js](https://github.com/pa7/heatmap.js): “Dynamic Heatmaps for the Web.” The archived documentation `e6ab602318dcb5e7ecac69b1#d893a12aa5d26ec8` adds “A DOM node where the heatmap canvas should be appended”. These identify three distinct plausible libraries in scope; proving a lower bound of three does not require an exhaustive count. |

Checks 3 and 4 are unknown: essential needs and a suitable review of all
relevant barriers are not documented. Check 5 is unknown under a strict target
scope: `heatmap-review-d127b33b9ee3eecd` reports heatmap.js was “too slow when
millions of points are involved”, but the author's DOTA2 batch-processing needs
extend beyond the specified browser use. Two checks assessed: **abstain**;
score 0, confidence 0 and no score citations are interface placeholders.

The prior assessments describe conditional three-check scores under broader
interpretations of independence or target scope; these should not be treated
as established by this conservative review. No frozen split or review record
is changed. Before any training or decision use, a human must review the
source context, applicability, possible held-out semantic overlap and the
complete proposed answer. No GPU or model inference was used.
