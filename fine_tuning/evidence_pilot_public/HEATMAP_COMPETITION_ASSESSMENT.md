# Heatmap competition: bounded public-source review

Candidate: `e6ab602318dcb5e7ecac69b1`, an alternative to heatmap.js for JavaScript HTML5 Canvas heatmaps. Review scope: browser-based two-dimensional point-density heatmaps, assessed from the four named project READMEs retrieved on 2026-12-05. This is a limited source review, not a market census, benchmark, user study, or independent test of functionality. Names count distinct products, not separate Leaflet.heat and its simpleheat dependency.

| Alternative | Documented fit and limits |
| --- | --- |
| [heatmap.js](https://github.com/pa7/heatmap.js) | Its README describes dynamic heatmaps for the web; the previously archived documentation describes a canvas container. Supports relevance to the candidate use; no speed measurement was made. |
| [simpleheat](https://github.com/mourner/simpleheat) | README describes a JavaScript Canvas heatmap library and point data, radius and gradient controls. Its claimed performance is untested. |
| [heatmap2d](https://github.com/vasturiano/heatmap2d) | README describes an HTML5 canvas point-density component, weighted points and incremental additions. Its claimed efficiency is untested. |

The author of [libheatmap](https://github.com/lucasb-eyer/libheatmap) says they tried heatmap.js and found it too slow with millions of points; they wanted to process many DOTA2 replays and also objected to the browser-only limitation. This is a developer's historical self-report, not a reproducible benchmark, a current release assessment, or proof that the proposed student prototype solves the problem. Their batch-processing needs extend beyond the browser scope; treating them as a target user for the competition check is an interpretation requiring review.

| Rubric competition check | Assessment |
| --- | --- |
| 1 two alternatives assessed | Supported: the three products above were compared against the stated browser Canvas density use, with relevant documented features and limitations. |
| 2 at most two | Contradicted: three distinct plausible libraries are identified within the stated scope. This lower bound does not require an exhaustive census. |
| 3 no complete alternative | Unknown: the idea does not specify a complete list of essential needs; a README review cannot establish that every candidate fails one. |
| 4 no exclusive barrier | Unknown: public source descriptions do not establish the absence of all relevant access or distribution barriers. |
| 5 users dissatisfied | Provisionally supported: libheatmap's author reports trying heatmap.js and experiencing a workload-specific performance limitation. The browser-scope fit is qualified above; a reviewer requiring a demonstrably browser-only target user should mark this unknown. |

On the qualified interpretation, 2 supported and 1 contradicted among 3 assessed yield provisional score 3, capped at 3, and heuristic confidence 0.20 given the user's scope ambiguity, historical report and documentation-only review. If check 5 is unknown, only 2 checks are assessed and the required outcome is abstention. This is not an approved label or viability verdict. Other five dimensions were not reassessed in this batch.

Collection: 5 URL attempts, 4 HTTP 200 source bodies archived and 1 HTTP 404 (the first simpleheat branch path); the corrected simpleheat path succeeded. Receipts, source hashes and raw bodies are in `archive-heatmap-review/` and `archive-heatmap-simpleheat/`. The isolated request is `heatmap-competition-reviewed.request.json`. `python -m fine_tuning.evidence_pilot_public.prepare_heatmap_competition` verified all four new bodies, byte lengths, SHA-256, excerpt membership, request schema and canonical held-out URL isolation against scorer-300 and v4; it checked v4 split hashes and modified no dataset. Previous pilot evidence is subject to its existing separate verifier. URL isolation does not establish semantic separation or cover every other dataset. No hosted AI was called.
