# OpenAPI pilot: demand evidence assessment

Training example `a93404eb4d8c1b2c265d22dd` in `t06-public-yc-context-corrected-v4` proposes an alternative Chrome extension generating an API specification. Its original idea, student profile, and rubric identifier are unchanged. This assessment focuses on the narrower problem of including authentication headers when discovering APIs. It is not a human-approved training label or evidence that the proposed idea already implements this capability. The earlier baseline-derived `source-openapi-auth-demand` and `openapi-auth-demand.request.json` are superseded by the v4 versions.

The approved policy is `rubrics/rubric-v1-proposed.md`, SHA-256 `54f3f77464c66fd292916d8466c926b87d669332d46559d74b3e52a69f66cb73`, bound to `fine_tuning/rubric-approval.json`. The policy text calls itself a draft; the separate approval record documents a human decision for the recorded hash.

| Demand check | Assessment and evidence |
| --- | --- |
| 1 target_reports_problem | Supported: `verified-openapi-auth` (item 38012423) asks for auth header documentation; `verified-openapi-auth-workaround` (item 38013617) describes the same need while using APIs. These are accounts of the problem in this particular thread. |
| 2 weekly_problem | Unknown: neither specifies frequency. |
| 3 two_users_report | Unknown: `ricberw` explicitly seconds earlier requests in the same thread, so independent reporting is not established. A separate archived thread has a question about auth detection (item 31356102), but it does not clearly report a user problem. |
| 4 workaround_spend | Supported: `verified-openapi-auth-workaround` explicitly says separately scraping persistent keys takes extra time. This is a qualitative self-report, not a measured duration or monetary spend. |
| 5 user_commitment | Unknown: neither report shows a measurable commitment to address this particular problem. |

Only two checks are assessable; the rubric requires abstention with score 0, confidence 0 and no citations as interface placeholders. These placeholders do not mean no demand. A third independently assessable check has not been found, so this candidate does not meet the requested threshold.

The added comment is in the archived HN Algolia thread response, item `38013617`, authored `ricberw`; its receipt is in `archive/receipts.json` with body SHA-256 `239b357d9af3579d98424f6719c98213b3272a53337eecc25d209661cced585f`, retrieved 2026-12-04. The request excerpt decodes HTML entities from the archived comment. The first comment, item `38012423`, is independently verified in that same body. Original and other pilot excerpts and their receipts are verified by `build_verified.py` and recorded in `input_sources.jsonl`. The request retains its pre-existing encoding artifacts in the idea to preserve it exactly.

Run `python -m fine_tuning.evidence_pilot_public.prepare_auth_demand` to reconstruct and verify the v4-derived request and prepared dataset offline. The existing pipeline recomputes the selected row's rule-teacher response and marks it `hand_checked: false`; that response is not this assessment and is not a human-reviewed label. The original constructed title excerpt is corrected using the verified pilot excerpt, while the additional v4 comment is retained and checked against the archive. The script checks original archive bytes, item attribution, rubric hash, request schema, split hashes, canonical held-out URL isolation, unchanged other train rows, and byte-identical heldouts. URL checks do not rule out semantic leakage, redirects, related content, or verdict-tuning overlap. Historical forum comments do not establish current or representative demand; review is needed before training or scoring decisions.
