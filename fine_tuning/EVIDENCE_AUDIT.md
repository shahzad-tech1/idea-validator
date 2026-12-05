# Groq pilot: evidence audit

This is a manual audit of the four recorded responses and the excerpts in their corresponding request files, using the proposed `rubric-v1`. It is not a review of the linked live pages, a human label, or a viability verdict. Each request contains one short source excerpt; the idea and student profile are separate inputs. The excerpts identify existing products but do not establish user demand, comparative performance, delivery feasibility, or safety. Citation ID membership alone does not establish support.

## Findings

| Example and recorded evidence | Response and assessment |
| --- | --- |
| `e6ab602318dcb5e7ecac69b1`: [request](groq-pilot-retry-journal/000000.request.json), [response](groq-pilot-retry-journal/000000.response.json). GitHub excerpt describes heatmap.js as a JavaScript canvas heatmap library. | All six dimensions abstain. The excerpt supplies no basis for three assessed checks in any dimension. However, the response omits all `features` and `evidence_ids`; the [first report](groq-pilot-first-report.json) records labeler validation failure for missing check statuses. |
| `0cae95b65afb6a41bcbc97da`: [request](groq-pilot-remaining-journal/000000.request.json), [response](groq-pilot-remaining-journal/000000.response.json). GitHub excerpt describes AudioKit's audio platform and target operating systems. | All six dimensions abstain with five unknown checks, zero confidence and no citations; the [current report](groq-pilot-current-report.json) records labeler validation success. The excerpt identifies one alternative but does not assess a competitive landscape or substantiate the other dimensions. |
| `a93404eb4d8c1b2c265d22dd`: [request](groq-pilot-remaining-journal/000001.request.json), [response](groq-pilot-remaining-journal/000001.response.json). Hacker News excerpt identifies OpenAPI DevTools as a Chrome extension generating an API spec. | All checks are unknown, yet every dimension has confidence 0.15 and cites the excerpt while calling itself an abstention. The proposed rubric requires zero confidence and no citations when fewer than three checks are assessed; 0.15 is outside its stated confidence tiers. The current report records labeler validation failure. The excerpt supports the existence and description of one tool, not the six asserted assessments. |
| `cda53ea43e7880b9cc0caf06`: [request](groq-pilot-remaining-journal/000002.request.json), [response](groq-pilot-remaining-journal/000002.response.json). YC excerpt describes Wevorce's aim to improve the divorce experience. | Demand check 1 (target users report the problem) is marked contradicted with confidence 0.2 and a citation; the excerpt contains no target-user report and does not explicitly contradict one. It should remain unknown on this evidence. Only one check is marked assessed, below the three-check minimum; the other five dimensions abstain. The current report records labeler validation failure. |

The responses use zero in all 24 dimension slots. Most are stated or formatted as abstentions; these placeholder zeros are not evidence of poor ideas. The Wevorce demand entry instead has positive confidence and an unsupported contradicted check, but still fails the minimum for a score. The heatmap response also treats lack of completed work as a learning limitation; the rubric permits credible prospective learning and artifact plans, although this brief idea alone does not establish such a plan. The same distinction applies to the other ideas.

## Evidence opportunities

These are possible next evidence-gathering steps, not findings that the evidence exists:

- **Demand:** identify target users and collect independent, attributable reports covering the problem, recurrence, workarounds and measurable commitments.
- **Competition and differentiation:** define the target use and essential needs; document a scoped, dated review of at least two alternatives, user dissatisfaction where available, and a repeatable comparison of any proposed advantage.
- **Feasibility and learning:** prepare a bounded prototype and learning plan tied to the supplied skills and available hours, with task estimates, resource and dependency assumptions, planned artifact, shareability and evaluation. Distinguish plans from completed outcomes.
- **Risk:** document scoped legal, privacy, safety, platform and dependency reviews for the actual proposed use, including relevant jurisdiction, method, unresolved concerns and mitigations.

The [current report](groq-pilot-current-report.json) covers the three remaining-journal responses, not all four; it also records one uncertain request and five not requested. It reports no recorded costs. These records do not establish the outcome or cost of uncertain requests. Human source and rubric review remains necessary before using pilot outputs as labels or scaling the pilot.
