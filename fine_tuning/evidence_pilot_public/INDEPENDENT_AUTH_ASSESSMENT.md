# OpenAPI authentication demand: additional public evidence

The isolated request `openapi-auth-independent.request.json` adds [HN item 38612627](https://news.ycombinator.com/item?id=38612627), a 2023-12-12 comment by NickFanion, retrieved 2026-12-05 from the HN Algolia item endpoint. The author says they have used Postman Interceptor for their use case and that figuring out authentication headers and calls remains the hard part; their edit says the developer subsequently added authentication support. The JSON response is archived byte-for-byte under `archive-independent-auth/bodies/` with SHA-256 `e32839af5e60f0f7ee8be5ccd755bb8ac4659beb354af5ae31665e0fd2518ffc`; the receipt records retrieval, HTTP status, headers and size. The collector checked robots and did not follow redirects.

For the historical scoped need of discovering authentication headers/calls when generating API specifications, a **provisional** assessment is:

| Check | State | Rationale |
| --- | --- | --- |
| 1 target reports problem | Supported | `verified-openapi-auth` (HN 38012423) requests documentation of auth headers. |
| 2 weekly problem | Unknown | No recurrence frequency is stated. |
| 3 two users report | Supported, qualified | The original commenter and NickFanion are distinct accounts in separate discussions; both describe difficulty or a need involving auth headers/calls in the context of OpenAPI DevTools. NickFanion refers to the earlier HN post and may have been influenced by it, so independence of identities and separate reports is observable but independence of experience is not proven. NickFanion's problem is broader than the original specific request to link tokens to the initial auth call. Treat this check as a provisional judgment requiring human review; if independence or exact scope is interpreted more strictly, mark unknown and abstain. |
| 4 workaround spend | Supported | `verified-openapi-auth-workaround` (HN 38013617) reports extra time scraping persistent keys separately. |
| 5 user commitment | Unknown | No measurable commitment to address this specific problem is established. |

Under the stated qualified interpretation, three supported checks out of three assessed produce score 3 (coverage cap 3), with heuristic confidence 0.20 due to age, limited scope and uncertain independence. This is a draft assessment, not a human-approved label, evidence of current demand, a representative prevalence estimate, or an overall viability verdict. The later author's edit reports added authentication support, which also limits conclusions about an unmet need today. The stricter reading produces two assessed checks and abstention; neither result should be used for training without review.

Run `python -m fine_tuning.evidence_pilot_public.prepare_independent_auth` offline to validate the new raw bytes, author and quote, request schema, source split hashes, and canonical URL isolation against the original scorer-300 and v4 validation/test splits. It writes only the separate request, preserving all datasets and their held-out bytes. URL checks do not establish semantic independence or eliminate overlap with other datasets. The existing prior evidence and its checks are documented in `AUTH_DEMAND_ASSESSMENT.md` and `prepare_auth_demand.py`; this script does not independently re-run all those prior checks. No hosted AI was called.
