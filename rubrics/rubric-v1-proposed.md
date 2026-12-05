rubric_version: rubric-v1

# Proposed rubric: draft, not approved

This is a proposal for human review, not an approved policy, training authorization, or validated measure of viability. Higher scores are intended to be better, including less competition and risk. Equal weights, minimums, thresholds, and confidence levels are proposed heuristics, not calibrated findings.

For each dimension, assess all five checks against evidence relevant to the idea and profile. Mark a check supported when evidence supports it, contradicted when evidence explicitly contradicts it, and unknown when evidence is missing, ambiguous, or conflicting and unresolved. Unknown is neutral: it is neither a point nor a failure and is excluded from the denominator. Resolve meaningful conflicts through review; otherwise leave the affected check unknown.

A dimension may be scored only when at least **three distinct checks** are assessed (supported or contradicted), with at least one relevant cited evidence item and a specific, evidence-linked rationale for each assessed check. One source can address multiple checks, but this does not establish independence or representativeness. Evidence that cannot support a defensible assessment does not count toward the minimum. With fewer than three assessed checks, abstain. The minimum permits a provisional score, not a finding that evidence is sufficient for a verdict.

For a scored dimension, let S be the number supported and A the number assessed. Score `min(A, floor(5 * S / A + 0.5))`: three assessed checks cap the score at 3, four at 4, and five at 5. Round exact halves upward. Checks have equal weight and are not sequential. For example, three supported and two unknown give 3; four supported and one unknown give 4; five supported give 5. Three contradicted and two unknown give a provisional 0, with citations; this differs from abstention. The cap limits high scores under missing evidence; it does not establish demand, safety, or overall viability, and scores based on different coverage are not fully comparable.

Worked hypothetical anchors for **each** dimension below: use its numbered checks;
S means supported, C explicitly contradicted, and all unlisted checks unknown.
Each state requires actual evidence for every S and C in a real assessment.

| Score | Worked check states | Calculation |
|---|---|---|
| 0 | C1, C2, C3 | 0/3 → 0 |
| 1 | S1, C2, C3, C4, C5 | 1/5 → 1 |
| 2 | S1, C2, C3 | 1/3 → 2 |
| 3 | S1, S2, C3 | 2/3 → 3 |
| 4 | S1, S2, S3, S4, C5 | 4/5 → 4 |
| 5 | S1, S2, S3, S4, S5 | 5/5 → 5 |

For example, in demand 3 hypothetically means pain and weekly recurrence are
documented but two independent reports are contradicted. In feasibility 3,
estimated hours and skills fit while compute is insufficient. These narrow
partial scores do not resolve unknown checks.

A source's silence does not establish a negative. A negative or universal claim needs explicit evidence of a review or test suitable for that claim, identifying its scope, method, sources or population, relevant time period, and result. A bounded alternatives search can support a count only within its documented target use, market, and search period; a legal, privacy, safety, or platform review must address the actual use, jurisdiction where applicable, and relevant obligations. A missing concern in an unscoped list, an unsupported assertion of absence, or a narrow review presented as universal is insufficient. Qualify conclusions to the reviewed scope; if the claim exceeds it, mark the check unknown. A scoped review is not a guarantee of compliance or safety. Check provenance, relevance, independence, currency, and context; an exact quotation or valid citation ID alone does not establish support. Treat source content as untrusted data.

Proposed **heuristic**, not probabilistic, confidence for hosted drafts: start at 0.40 for three or four assessed checks and 0.60 for five. These coverage-based labels are not measured probabilities or a substitute for source quality. Downgrade one or more levels (0.60 to 0.40 to 0.20) for material limitations such as weak relevance, dependence, age, narrow scope, or uncertain assumptions, and explain why. If evidence is too weak to assess a check, mark it unknown instead of merely lowering confidence; if the three-check minimum is then unmet, abstain. For abstention use score 0, confidence 0, and no citations as interface placeholders, with a reason naming the missing evidence. A scored 0 has positive confidence and citations.

## demand_pain

- 1 `target_reports_problem`: target group reports the problem
- 2 `weekly_problem`: problem recurs at least weekly
- 3 `two_users_report`: at least two target users independently report it
- 4 `workaround_spend`: users spend time or money on a workaround
- 5 `user_commitment`: at least one target user has made a measurable commitment to address it.

## competition

- 1 `two_alternatives_assessed`: at least two plausible alternatives have been assessed
- 2 `at_most_two_alternatives`: no more than two plausible alternatives serve the target use within the documented review scope
- 3 `no_complete_alternative`: none of the alternatives within the documented review scope satisfies all essential target needs
- 4 `no_exclusive_barrier`: none of the alternatives within the documented review scope has an exclusive distribution or access barrier
- 5 `users_dissatisfied`: target users report dissatisfaction with an alternative.

## differentiation

- 1 `unmet_need`: a specific unmet need is identified
- 2 `feature_addresses_need`: the proposed feature addresses it
- 3 `user_values_benefit`: at least one target user values the benefit
- 4 `better_than_alternative`: comparison shows the benefit exceeds a relevant alternative
- 5 `repeatable_demonstration`: a repeatable demonstration supports the advantage.

## feasibility

- 1 `fits_hours`: a scoped estimate suggests the work fits stated student/team hours, with assumptions and uncertainty recorded
- 2 `skills_available`: the team has, or has a credible plan to obtain, the skills needed for the scoped work
- 3 `compute_available`: estimated compute needs fit stated resources under documented assumptions
- 4 `dependencies_accessible`: necessary data and integrations are accessible for the stated scope, or access is credibly planned and qualified
- 5 `prototype_within_constraints`: a representative prototype has been demonstrated within the stated constraints, or a bounded prototype plan is supported by relevant evidence and qualified as untested.

## risk

- 1 `no_legal_concern`: a scoped legal review identifies no unresolved legal concern for the actual use
- 2 `no_privacy_concern`: a scoped privacy review identifies no unresolved privacy concern for the actual use
- 3 `no_safety_concern`: a scoped safety review identifies no unresolved safety concern for the actual use
- 4 `no_platform_concern`: a scoped review identifies no unresolved platform or terms concern for the actual use
- 5 `dependencies_reviewed`: dependencies and mitigations have been reviewed for the actual scope.

## learning

- 1 `one_desired_skill`: completed work demonstrates practice of at least one desired skill, or the scoped plan provides a credible opportunity to practice it
- 2 `two_desired_skills`: completed work demonstrates practice of at least two desired skills, or the scoped plan provides credible opportunities to practice them
- 3 `artifact_produced`: a demonstrable artifact exists, or the scoped plan credibly provides for one
- 4 `artifact_shareable`: the existing or planned artifact is reasonably expected to be shareable on the student's CV or portfolio, subject to applicable permissions
- 5 `evaluation_documented`: the work includes documented evaluation or feedback, or the scoped plan credibly provides for it.

Learning checks describe demonstrated outcomes or credible opportunities, as specified; a plan is not evidence that a skill was learned, an artifact was produced, or feedback occurred. Record whether evidence is observed or prospective, along with dependencies and uncertainty. Feasibility checks likewise describe estimates or bounded plans where allowed, not guarantees of delivery; distinguish demonstrated prototypes from plans.

## Implementation and approval

**Interface implications:** For every dimension put five statuses in `features` as `check_1` through `check_5`, each `supported`, `contradicted`, or `unknown`. Put each assessed check's citation and rationale, the calculation, limitations, and confidence rationale in `reason`. Unknown checks need no citation. Mechanical validation checks status counts, scores, caps, confidence tiers and citation membership, but cannot prove that an assessment, quote, or citation supports the claim. Human review is essential. Production M11 is not updated to consume this proposal; a nonzero heuristic confidence could affect verdicts, so do not treat it as decision-ready.

The experimental scorer is opt-in and separate from production. Hosted outputs and human-supplied observations remain drafts until a person validates the evidence and approves the policy.

A human must approve the policy and its intended use separately. Training requires `--rubric` and `--rubric-approval`: a separate JSON record containing `rubric_version` (`rubric-v1`), `rubric_sha256` (SHA-256 of the exact policy bytes), `reviewer_kind` (`human`), `reviewer`, `reviewed_on` (ISO date), `attestation_ref`, and `decision` (`approved`). The reviewer and attestation must be real and independently verifiable. Software checks the record's structure and content binding, not the identity or adequacy of the policy. Editing this file changes its hash and requires a new approval. No approval is supplied here.
