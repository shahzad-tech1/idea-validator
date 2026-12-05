# Proposed rubric and scorer: draft, not approved

This proposal follows the requested guide page 7 format and project description page 4 direction. It is not an approved rubric, training authorization, or business-decision policy. All examples are hypothetical inventions, not real sources, observations, or approvals. Higher is better in every dimension, including fewer or weaker competitors and less risk. These numerical rules are proposed rather than guide-prescribed or calibrated.

Each dimension has five binary checks below. A check is assessed as supported or explicitly contradicted. Assess at least three checks to score a dimension; otherwise abstain. Unknown checks are omitted from the denominator. For A assessed checks and S supported checks, the score is `min(A, floor(5*S/A + 0.5))`: the supported fraction is scaled to five, rounded half up, and capped at the assessed count. With three or four assessed checks, the maximum is respectively 3 or 4. These equal-weight heuristics are not a validated measure of business viability.

| Dimension | Five checks, in order (identifier: proposed criterion) |
|---|---|
| demand_pain | 1 `target_reports_problem`: target group reports the problem; 2 `weekly_problem`: problem recurs at least weekly; 3 `two_users_report`: at least two target users independently report it; 4 `workaround_spend`: users spend time or money on a workaround; 5 `user_commitment`: at least one target user has made a measurable commitment to address it. |
| competition | 1 `two_alternatives_assessed`: at least two plausible alternatives have been assessed; 2 `at_most_two_alternatives`: no more than two plausible alternatives serve the target use; 3 `no_complete_alternative`: none satisfies all essential target needs; 4 `no_exclusive_barrier`: none has an exclusive distribution or access barrier; 5 `users_dissatisfied`: target users report dissatisfaction with an alternative. |
| differentiation | 1 `unmet_need`: a specific unmet need is identified; 2 `feature_addresses_need`: the proposed feature addresses it; 3 `user_values_benefit`: at least one target user values the benefit; 4 `better_than_alternative`: comparison shows the benefit exceeds a relevant alternative; 5 `repeatable_demonstration`: a repeatable demonstration supports the advantage. |
| feasibility | 1 `fits_hours`: estimated work fits available student/team hours; 2 `skills_available`: required skills are available; 3 `compute_available`: required compute fits available resources; 4 `dependencies_accessible`: necessary data and integrations are accessible; 5 `prototype_within_constraints`: a representative technical prototype works within those constraints. |
| risk | 1 `no_legal_concern`: no unresolved legal concern is identified for the scope; 2 `no_privacy_concern`: no unresolved privacy concern is identified; 3 `no_safety_concern`: no unresolved safety concern is identified; 4 `no_platform_concern`: no unresolved platform or terms concern is identified; 5 `dependencies_reviewed`: dependencies and mitigations have been reviewed for the actual scope. |
| learning | 1 `one_desired_skill`: at least one desired skill is practiced; 2 `two_desired_skills`: at least two desired skills are practiced; 3 `artifact_produced`: a demonstrable artifact is produced; 4 `artifact_shareable`: the artifact can be shared on the student's CV or portfolio; 5 `evaluation_documented`: work includes documented evaluation or feedback. |

## Hypothetical worked examples for each level

In each cell the listed numbered checks are hypothetically supported and every unlisted check is hypothetically contradicted by reviewed evidence. All five checks are assessed, so each example's score equals the number of listed checks. The examples are compact scenarios defined by the checks in the table above; they are not source claims. Other combinations can yield the same score. Absence of evidence alone cannot contradict a check. For example, three supported checks out of four assessed score 4, while one supported check out of three assessed scores 2.

| Dimension | Level 0 | Level 1 | Level 2 | Level 3 | Level 4 | Level 5 |
|---|---|---|---|---|---|---|
| Demand | None supported = 0 | 1 = 1 | 1, 2 = 2 | 1, 2, 3 = 3 | 1, 2, 3, 4 = 4 | 1, 2, 3, 4, 5 = 5 |
| Competition | None supported = 0 | 1 = 1 | 1, 2 = 2 | 1, 2, 3 = 3 | 1, 2, 3, 4 = 4 | 1, 2, 3, 4, 5 = 5 |
| Differentiation | None supported = 0 | 1 = 1 | 1, 2 = 2 | 1, 2, 3 = 3 | 1, 2, 3, 4 = 4 | 1, 2, 3, 4, 5 = 5 |
| Feasibility | None supported = 0 | 1 = 1 | 1, 2 = 2 | 1, 2, 3 = 3 | 1, 2, 3, 4 = 4 | 1, 2, 3, 4, 5 = 5 |
| Risk | None supported = 0 | 1 = 1 | 1, 2 = 2 | 1, 2, 3 = 3 | 1, 2, 3, 4 = 4 | 1, 2, 3, 4, 5 = 5 |
| Learning | None supported = 0 | 1 = 1 | 1, 2 = 2 | 1, 2, 3 = 3 | 1, 2, 3, 4 = 4 | 1, 2, 3, 4, 5 = 5 |

## Opt-in API and evidence requirements

`services.agentic.scorers.score_draft` requires `opt_in=True` and accepts `EvidenceItem` records and `DraftObservation` records. Each observation specifies dimension, check identifier, Boolean outcome, evidence ID, an exact nonempty excerpt from that evidence, and the assessor's rationale. `True` means the evidence supports the check and `False` means it explicitly contradicts it. Omit an unknown check. The scorer rejects duplicate checks, invalid IDs, missing rationales, mismatched excerpts, and the explicit contradictions that two target users report a problem but the target group does not, or that two desired skills are practiced but one is not. Other semantic contradictions require human review.

The assessor must check source provenance, relevance, independence and context and explain how each excerpt supports or contradicts the check. Exact quote matching does not establish those properties. A source's silence does not prove a negative: claims such as no legal concern require scoped positive review. A source may support multiple checks, with a distinct rationale for each. Resolve conflicts between sources through review or omit the check. The scorer cannot verify meaning and does not infer facts from prose.

Dimensions with three or four assessed checks receive provisional confidence 0.4; those with five receive 0.6. These are not calibrated probabilities or source-quality measurements. Outputs include the supported and assessed check counts. Evidence IDs are deduplicated and sorted from assessed checks. Fewer than three assessed checks cause dimension abstention; a partially populated lane is marked abstained while retaining any scored dimensions. An assessed level zero is different from abstention. Outputs carry `rubric-v1-proposed` and `human-assessed-draft-rubric-v1`; opt-in is permission to experiment, not approval.

Production M9 calls `services/workflow_providers.py::score_evidence` and remains unchanged. Integrating this draft needs an explicitly versioned request for observations and opt-in, provenance and guardrail review, and continued decision abstention for draft results. Do not use these scores as training labels or validated verdict inputs. No approval is recorded here.
