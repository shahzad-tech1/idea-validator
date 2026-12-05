# Human review packet: train

Drafts only. A packet is not a review or approval. Inspect each source and the exact excerpt, then evaluate every reason, citation, score and confidence.

Accept only a correct answer; reject an incorrect answer; defer unresolved items; correct in a new dataset copy and review the new content hash. See fine_tuning/HUMAN_REVIEW.md.

A zero-confidence, uncited score can represent abstention, not a low score. If anchors are absent or inadequate, do not invent them.

## Rubric supplied (D:/SCD_Project/rubrics/rubric-v1-proposed.md)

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

## Example

    {
      "example_id": "e6ab602318dcb5e7ecac69b1",
      "content_sha256": "0ac90b6d9e0d4891592ae9e572425e3cefd9b02726901f87c396390f8ffbaa9c",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "e6ab602318dcb5e7ecac69b1",
          "evidence_id": "e6ab602318dcb5e7ecac69b1#d893a12aa5d26ec8",
          "platform": "github",
          "quote": "pa7/heatmap.js. 🔥 JavaScript Library for HTML5 canvas based heatmaps",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/pa7/heatmap.js"
        },
        {
          "card_id": "e6ab602318dcb5e7ecac69b1",
          "evidence_id": "readme:5dafc49b37e1fbb889ceb048",
          "platform": "github",
          "quote": "# heatmap.js\nDynamic Heatmaps for the Web.",
          "retrieved_at": "2026-12-04T11:37:47+00:00",
          "source": "github_readme",
          "url": "https://github.com/pa7/heatmap.js/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "JavaScript",
            "CSS"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to pa7/heatmap.js. Use case: 🔥 JavaScript Library for HTML5 canvas based heatmaps"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "a93404eb4d8c1b2c265d22dd",
      "content_sha256": "3171ea7ee3abe7d1e44ba956b0532a534342d1e0dbfbcabbd7fe181338289456",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "a93404eb4d8c1b2c265d22dd",
          "evidence_id": "hn-title-5f989c88789bbc894eb585fd452a340f20f49d7997207f755b3a9d365501bb90",
          "platform": "hackernews",
          "quote": "Show HN: OpenAPI DevTools – Chrome extension that generates an API spec",
          "retrieved_at": "2026-12-04T11:57:17+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=38012032"
        },
        {
          "card_id": "a93404eb4d8c1b2c265d22dd",
          "evidence_id": "hn:e84c1152c557fb841b2c154d",
          "platform": "hackernews",
          "quote": "Had in mind to build something like this for quite some time to quickly explore undocumented APIs",
          "retrieved_at": "2026-12-04T11:57:17+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=38012167"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to OpenAPI DevTools – Chrome extension that generates an API spec. Use case: Show HN: OpenAPI DevTools – Chrome extension that generates an API spec"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "cda53ea43e7880b9cc0caf06",
      "content_sha256": "56004b71484fa356aea42093e0c5ea7fb5201a45e49c685c6a72cae5e3ef2de6",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:yc_oss_directory"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "cda53ea43e7880b9cc0caf06",
          "evidence_id": "yc-directory-69ade18728efd05467e6a193460120daa3a8f9997d26ef081a95e12b1c1730c4",
          "platform": "yc",
          "quote": "Instead of each spouse \"lawyering up,\"​ Wevorce brings them together to work with a specially-trained attorney-mediator who guides the couple through a defined, but fully customized, settlement process.",
          "retrieved_at": "2026-12-04T19:17:05+00:00",
          "source": "yc_oss_directory",
          "url": "https://yc-oss.github.io/api/companies/all.json"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Wevorce. Use case: Changing divorce for good by making it a way less horrible experience…"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "0cae95b65afb6a41bcbc97da",
      "content_sha256": "7fe34a77047f4c2ec64d02cbec6e7ecf57a1e26154165f38e34ea1c126d2969b",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "0cae95b65afb6a41bcbc97da",
          "evidence_id": "0cae95b65afb6a41bcbc97da#175262d751ecf45c",
          "platform": "github",
          "quote": "AudioKit/AudioKit. Audio synthesis, processing, & analysis platform for iOS, macOS and tvOS",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/AudioKit/AudioKit"
        },
        {
          "card_id": "0cae95b65afb6a41bcbc97da",
          "evidence_id": "readme:09f640e91cfec1c1b20f682f",
          "platform": "github",
          "quote": "AudioKit is an audio synthesis, processing, and analysis platform for iOS, macOS (including Catalyst), and tvOS.",
          "retrieved_at": "2026-12-04T11:37:50+00:00",
          "source": "github_readme",
          "url": "https://github.com/AudioKit/AudioKit/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to AudioKit/AudioKit. Use case: Audio synthesis, processing, & analysis platform for iOS, macOS and tvOS"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "d62f8ce7d4e4128449f118f3",
      "content_sha256": "e21063fb58a2e7df60b66ea1f15a9ba7951ff0a59730b13e2ab3eb78645e44a7",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "d62f8ce7d4e4128449f118f3",
          "evidence_id": "hn-title-d9cd24e17d9967dede72f08047e76fafec3bdf7129447ae350ec87c76c108f76",
          "platform": "hackernews",
          "quote": "Show HN: JS library to make your website instant",
          "retrieved_at": "2026-12-04T11:57:19+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=7201353"
        },
        {
          "card_id": "d62f8ce7d4e4128449f118f3",
          "evidence_id": "hn:653b53568f50114bfaf06a5c",
          "platform": "hackernews",
          "quote": "What I don't want is some library accessing sites without my permission. I usually place mouse over links to see what URL it points to and I sometimes do not wish to click.",
          "retrieved_at": "2026-12-04T11:57:19+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=7201399"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to JS library to make your website instant. Use case: Show HN: JS library to make your website instant"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "c5e893d8f469ebd7e3bad8af",
      "content_sha256": "b402729fc719726d76706a0c5bbb04a98892a2c6834535e6bfe7ecb070fa692c",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "c5e893d8f469ebd7e3bad8af",
          "evidence_id": "c5e893d8f469ebd7e3bad8af#65644749c03a6f82",
          "platform": "github",
          "quote": "DreambigOu/ELI5. ELI5 — A Claude Code skill that explains anything to anyone: kids, managers, engineers, parents. Adapts tone, vocabulary, and analogies to match the audience.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/DreambigOu/ELI5"
        },
        {
          "card_id": "c5e893d8f469ebd7e3bad8af",
          "evidence_id": "readme:425a44046bfdb4e170415358",
          "platform": "github",
          "quote": "A [Claude Code](https://claude.ai) skill that explains anything to anyone",
          "retrieved_at": "2026-12-04T11:37:52+00:00",
          "source": "github_readme",
          "url": "https://github.com/DreambigOu/ELI5/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to DreambigOu/ELI5. Use case: ELI5 — A Claude Code skill that explains anything to anyone: kids, managers, engineers, parents. Adapts tone, vocabulary, and analogies to match the audience."
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "9338b43780b8d68ef983a05e",
      "content_sha256": "c45c288a9c8011c8d6516718e1ee8b3e8e1e98ac08d128e1120960a2ce6c5e8c",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "9338b43780b8d68ef983a05e",
          "evidence_id": "hn-title-1e4766029b717750856b76568626fa06508abe8110e5c4f95a3027876768d7ef",
          "platform": "hackernews",
          "quote": "Show HN: Beepberry – a portable e-paper computer for hackers",
          "retrieved_at": "2026-12-04T11:57:22+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=35976488"
        },
        {
          "card_id": "9338b43780b8d68ef983a05e",
          "evidence_id": "hn:18180e34f1bc71420eb95585",
          "platform": "hackernews",
          "quote": "Excellent idea. Am close to ordering. You say e-paper, but the technical drawing “Sharp Memory LCD” which sounds different to me. And it would be great to have a case, or a 3d file.",
          "retrieved_at": "2026-12-04T11:57:22+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=35976976"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "JavaScript",
            "CSS"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Beepberry – a portable e-paper computer for hackers. Use case: Show HN: Beepberry – a portable e-paper computer for hackers"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 1
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: lexical leads require human assessment; they do not establish a rubric score.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "e14871af81b18377872924d1",
      "content_sha256": "434cef9d3e2542816fdf6957ad53ea6c9319c5b45439ea0bd2c4b68ee09cda38",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "e14871af81b18377872924d1",
          "evidence_id": "e14871af81b18377872924d1#2b9597e4b6e6c2cb",
          "platform": "github",
          "quote": "cwuom/NeriPlayer. A native Android audio player that combines multi-source streaming, local control, rich lyrics, and self-hosted sync. / ✨ 一个把多源在线播放、本地管理、歌词体验和自建同步做进原生 Android 的音频播放器 🎵",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/cwuom/NeriPlayer"
        },
        {
          "card_id": "e14871af81b18377872924d1",
          "evidence_id": "readme:f100a51bcb839920f65f02ce",
          "platform": "github",
          "quote": "聚合多平台音源、本地曲库、自建音乐服务器（预览版）与逐字歌词的原生 Android 音频播放器",
          "retrieved_at": "2026-12-04T11:37:54+00:00",
          "source": "github_readme",
          "url": "https://github.com/cwuom/NeriPlayer/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "JavaScript",
            "CSS"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to cwuom/NeriPlayer. Use case: A native Android audio player that combines multi-source streaming, local control, rich lyrics, and self-hosted sync. / ✨ 一个把多源在线播放、本地管理、歌词体验和自建同步做进原生 Android 的音频播放器 🎵"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "6ea9f98a778cb031436d5a94",
      "content_sha256": "a6541fc9ade85ca3e2e22e080f7a455efe73398d7399d8546f0515077529571f",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "6ea9f98a778cb031436d5a94",
          "evidence_id": "hn-title-38acab2c242beff311d4b1b06acee1ea33d78c8f8fff3930b10d5945be305b94",
          "platform": "hackernews",
          "quote": "Show HN: Obsidian for Mobile – Plain-text knowledge base on the go",
          "retrieved_at": "2026-12-04T11:57:26+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=27807850"
        },
        {
          "card_id": "6ea9f98a778cb031436d5a94",
          "evidence_id": "hn:a963afa94d290abdcaa9b2eb",
          "platform": "hackernews",
          "quote": "Obsidian is by far the best — it's become my personal journal, my knowledge base, a quick and dirty blog, a place to keep loose notes.",
          "retrieved_at": "2026-12-04T11:57:26+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=27807869"
        },
        {
          "card_id": "6ea9f98a778cb031436d5a94",
          "evidence_id": "hn:e72dec9021cdaed02e45e65e",
          "platform": "hackernews",
          "quote": "Though the only thing I think needs improvement is the outlining ability - it does not feel very intuitive in Obsidian. This is the reason I use LogSeq along with Obsidian.",
          "retrieved_at": "2026-12-04T11:57:26+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=27807890"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Obsidian for Mobile – Plain-text knowledge base on the go. Use case: Show HN: Obsidian for Mobile – Plain-text knowledge base on the go"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "7c324e0b011540629f85a1af",
      "content_sha256": "0bec117cfc7e68603d2eb5c1647a8f4ffb8b372fde3481f683d527f1b18be76c",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "7c324e0b011540629f85a1af",
          "evidence_id": "7c324e0b011540629f85a1af#5c2fd620236d86d4",
          "platform": "github",
          "quote": "ridafkih/keeper.sh. Calendar sync tool & universal calendar MCP server. Aggregate, sync and control calendars on Google, Outlook, Office 365, iCloud, CalDAV or ICS.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/ridafkih/keeper.sh"
        },
        {
          "card_id": "7c324e0b011540629f85a1af",
          "evidence_id": "readme:fe54c450278239bf6b346c68",
          "platform": "github",
          "quote": "Keeper.sh is a simple & open-source calendar syncing tool.",
          "retrieved_at": "2026-12-04T11:37:56+00:00",
          "source": "github_readme",
          "url": "https://github.com/ridafkih/keeper.sh/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to ridafkih/keeper.sh. Use case: Calendar sync tool & universal calendar MCP server. Aggregate, sync and control calendars on Google, Outlook, Office 365, iCloud, CalDAV or ICS."
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "97f9d81e1e758a7a448b47d8",
      "content_sha256": "5f67f41822f32f70c6e6f178e623e1d66fb9980f95ff7dace43473264fb94256",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "97f9d81e1e758a7a448b47d8",
          "evidence_id": "hn-title-bf7dd1e2ba74af4f3f612ed15b4d4983cee5eee7053993edd5497c04062d78cb",
          "platform": "hackernews",
          "quote": "Show HN: Control your Bose headphones from your Mac's menubar",
          "retrieved_at": "2026-12-04T11:57:30+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=27034904"
        },
        {
          "card_id": "97f9d81e1e758a7a448b47d8",
          "evidence_id": "hn:2fc50a861d523afbd4631a2d",
          "platform": "hackernews",
          "quote": "Started running into problems where because I didn't have visibility on the battery level they would die on me during focused work or meetings",
          "retrieved_at": "2026-12-04T11:57:30+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=27034961"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Control your Bose headphones from your Mac's menubar. Use case: Show HN: Control your Bose headphones from your Mac's menubar"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "3f15b4107cc0db45aef29f7e",
      "content_sha256": "602eac71e4c8b75705f858d39c85914654af376e491e825775ae3fad3c06894c",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:yc"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "3f15b4107cc0db45aef29f7e",
          "evidence_id": "3f15b4107cc0db45aef29f7e#42f6b006b59a3669",
          "platform": "yc",
          "quote": "Hotspots. Real-time analytics (acq by TWTR, 2012)",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/hotspots"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Hotspots. Use case: Real-time analytics (acq by TWTR, 2012)"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "bff23877975f3d2b2ee6880a",
      "content_sha256": "e0a61e951cce205cc418f8353c7dc4ca35b62c8d2f5678aafd59fd43ae2460b7",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "bff23877975f3d2b2ee6880a",
          "evidence_id": "bff23877975f3d2b2ee6880a#630223b112bbdb1c",
          "platform": "github",
          "quote": "Splode/pomotroid. :tomato: Simple and visually-pleasing Pomodoro timer",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/Splode/pomotroid"
        },
        {
          "card_id": "bff23877975f3d2b2ee6880a",
          "evidence_id": "readme:fc21d1388bac087465aa94c7",
          "platform": "github",
          "quote": "<p align=\"center\">Simple and visually-pleasing Pomodoro timer.</p>",
          "retrieved_at": "2026-12-04T11:37:58+00:00",
          "source": "github_readme",
          "url": "https://github.com/Splode/pomotroid/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Splode/pomotroid. Use case: :tomato: Simple and visually-pleasing Pomodoro timer"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "65a5e7db7f6d8025ba9489ad",
      "content_sha256": "b727b9dde74add5ce59abea9a6b4cefa669f373d1954c5625e19d655d8d79484",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "65a5e7db7f6d8025ba9489ad",
          "evidence_id": "hn-title-4958287aa56dc19f0c694053322b69fa80aa7b49ecaccac981e9c64bf91dff5b",
          "platform": "hackernews",
          "quote": "Show HN: Automatic weekly meal planner, also plans your leftovers",
          "retrieved_at": "2026-12-04T11:57:33+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=5640336"
        },
        {
          "card_id": "65a5e7db7f6d8025ba9489ad",
          "evidence_id": "hn:c8438ecb26bdbf08d75ee15a",
          "platform": "hackernews",
          "quote": "Then I see the meals generated and I think, well, I'm a vegetarian so this chicken won't work, but then BAM I see the vegetarian button.",
          "retrieved_at": "2026-12-04T11:57:33+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=5640356"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "JavaScript",
            "CSS"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Automatic weekly meal planner, also plans your leftovers. Use case: Show HN: Automatic weekly meal planner, also plans your leftovers"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "44056a99b245a093c678c01c",
      "content_sha256": "f32b471799c558239435b9126e352bf4a9f4b6919a47ec5547152e76bd327616",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "44056a99b245a093c678c01c",
          "evidence_id": "44056a99b245a093c678c01c#effd7186d1e8e992",
          "platform": "github",
          "quote": "blackcandy-org/blackcandy. A self hosted music streaming server",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/blackcandy-org/blackcandy"
        },
        {
          "card_id": "44056a99b245a093c678c01c",
          "evidence_id": "readme:4f8a3e39508f14cf7f9b5c76",
          "platform": "github",
          "quote": "Black Candy is a self-hosted music streaming server, your personal music center.",
          "retrieved_at": "2026-12-04T11:38:01+00:00",
          "source": "github_readme",
          "url": "https://github.com/blackcandy-org/blackcandy/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to blackcandy-org/blackcandy. Use case: A self hosted music streaming server"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "274e96d6bde56afc36d1bde3",
      "content_sha256": "9cc08132fbc6aaf3e7e46b87d3f8842002283e3ddf0d07c102317a7d5378c7cc",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "274e96d6bde56afc36d1bde3",
          "evidence_id": "hn-title-6d03731d241894c63f14861acf148ac9a081786687c4bfcf6b62684506a60c7a",
          "platform": "hackernews",
          "quote": "Show HN: git-bug – Distributed bug tracker embedded in git",
          "retrieved_at": "2026-12-04T11:57:34+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=17782121"
        },
        {
          "card_id": "274e96d6bde56afc36d1bde3",
          "evidence_id": "hn:c267efadd3bb9c097df02a24",
          "platform": "hackernews",
          "quote": "I wonder if the nature of embedding the bug reports in the repo makes it largely inaccessible to your typical QA and support personnel",
          "retrieved_at": "2026-12-04T11:57:34+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=17782374"
        },
        {
          "card_id": "274e96d6bde56afc36d1bde3",
          "evidence_id": "hn:9f5fdba59f09199355725253",
          "platform": "hackernews",
          "quote": "The one thing that I'm not sure about is the separate `git bug push/pull` commands. I guess it makes sense, but I'd prefer ordinary `git pull/push/fetch/merge` to seamlessly handle syncing bugs around.",
          "retrieved_at": "2026-12-04T11:57:34+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=17782372"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to git-bug – Distributed bug tracker embedded in git. Use case: Show HN: git-bug – Distributed bug tracker embedded in git"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "fcdd476aaf4b03f170ccb414",
      "content_sha256": "aecaf0bae4d658af40a8bb9363a0be37527509af9ee8e37c3f0cf324db49c6c5",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "fcdd476aaf4b03f170ccb414",
          "evidence_id": "fcdd476aaf4b03f170ccb414#a394393fe52dc9e1",
          "platform": "github",
          "quote": "neutraltone/awesome-stock-resources. :city_sunrise: A collection of links for free stock photography, video and Illustration websites",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/neutraltone/awesome-stock-resources"
        },
        {
          "card_id": "fcdd476aaf4b03f170ccb414",
          "evidence_id": "readme:e40e78d931431efe3ace8b12",
          "platform": "github",
          "quote": "> A curated list of awesome stock photography, video and illustration websites.",
          "retrieved_at": "2026-12-04T11:38:03+00:00",
          "source": "github_readme",
          "url": "https://github.com/neutraltone/awesome-stock-resources/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to neutraltone/awesome-stock-resources. Use case: :city_sunrise: A collection of links for free stock photography, video and Illustration websites"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "ce4df85b5730588550d18d7e",
      "content_sha256": "89bd0464a699b3e0efd8809619416e8cb286eb3008959777e549c6cdea800c22",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "ce4df85b5730588550d18d7e",
          "evidence_id": "hn-title-b67ccc3959dc5e901fb5547f6d45d50b840fe6bb3dc82afab4e901bc50ee7950",
          "platform": "hackernews",
          "quote": "Show HN: I spent two years working on an HTML5 game. I finally released it",
          "retrieved_at": "2026-12-04T11:57:43+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=4684696"
        },
        {
          "card_id": "ce4df85b5730588550d18d7e",
          "evidence_id": "hn:8c24f3161e2eee6e69c91a78",
          "platform": "hackernews",
          "quote": "Please release a simple playable demo. The video is enough to intrigue me, but not enough to get me to buy.",
          "retrieved_at": "2026-12-04T11:57:43+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=4684913"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "JavaScript",
            "CSS"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to I spent two years working on an HTML5 game. I finally released it. Use case: Show HN: I spent two years working on an HTML5 game. I finally released it"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "489a0706e240cc4df2c81c0e",
      "content_sha256": "5acd2a27eac6db679bf50ddb77ee0212e7e647deb0dd1d222b76aae2edd857a4",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "489a0706e240cc4df2c81c0e",
          "evidence_id": "489a0706e240cc4df2c81c0e#d9513b91a497240c",
          "platform": "github",
          "quote": "jwilber/roughViz. Reusable JavaScript library for creating sketchy/hand-drawn styled charts in the browser.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/jwilber/roughViz"
        },
        {
          "card_id": "489a0706e240cc4df2c81c0e",
          "evidence_id": "readme:93c2b61a42c8e6eac304ddee",
          "platform": "github",
          "quote": "**roughViz.js** is a reusable JavaScript library for creating sketchy/hand-drawn styled charts in the browser, based on D3v5, roughjs, and handy.",
          "retrieved_at": "2026-12-04T11:38:07+00:00",
          "source": "github_readme",
          "url": "https://github.com/jwilber/roughViz/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to jwilber/roughViz. Use case: Reusable JavaScript library for creating sketchy/hand-drawn styled charts in the browser."
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "913740ed4380dc54059e15ed",
      "content_sha256": "d71e970d8c63693c45e441e5b25297503f5b2bb64c4a5c2c274b51e5484e0dfd",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "913740ed4380dc54059e15ed",
          "evidence_id": "hn-title-cfeddb237f17c3baa223c11eed3cb3437415497b9f8734385383865ce5bcf78a",
          "platform": "hackernews",
          "quote": "Show HN: Twitch Roulette – Find and chat with streamers who are streaming alone",
          "retrieved_at": "2026-12-04T11:57:55+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=23114103"
        },
        {
          "card_id": "913740ed4380dc54059e15ed",
          "evidence_id": "hn:c06d4b607b91bf897b48fdf1",
          "platform": "hackernews",
          "quote": "Not sure if I'm getting unlucky or the results are cached but quite a few of the streamers who popped up were offline.",
          "retrieved_at": "2026-12-04T11:57:55+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=23114176"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "JavaScript",
            "CSS"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Twitch Roulette – Find and chat with streamers who are streaming alone. Use case: Show HN: Twitch Roulette – Find and chat with streamers who are streaming alone"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "3342184b2a72b19914ca18f7",
      "content_sha256": "018b0fbc57bf48e5ae16b7b622ed5b5f06170e2d3a8734c94cfe9367fd130e20",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "3342184b2a72b19914ca18f7",
          "evidence_id": "3342184b2a72b19914ca18f7#9a606025d03d5ffc",
          "platform": "github",
          "quote": "alamkanak/Android-Week-View. Android Week View is an android library to display calendars (week view or day view) within the app. It supports custom styling.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/alamkanak/Android-Week-View"
        },
        {
          "card_id": "3342184b2a72b19914ca18f7",
          "evidence_id": "readme:6279a6f7280c35712bb927ce",
          "platform": "github",
          "quote": "**Android Week View** is an android library to display calendars (week view or day view) within the app. It supports custom styling.",
          "retrieved_at": "2026-12-04T11:38:09+00:00",
          "source": "github_readme",
          "url": "https://github.com/alamkanak/Android-Week-View/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to alamkanak/Android-Week-View. Use case: Android Week View is an android library to display calendars (week view or day view) within the app. It supports custom styling."
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "a01b45085f3fba9a467dea9b",
      "content_sha256": "d5acd87971a9045838dd800de95448f30f7a9767df76449bd24cd22c4f380952",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "a01b45085f3fba9a467dea9b",
          "evidence_id": "hn-title-447a8ea9bc3962f10e3161157856f854de9dced7697863eff697064ce88555eb",
          "platform": "hackernews",
          "quote": "Show HN: Divjoy – React Codebase and UI Generator",
          "retrieved_at": "2026-12-04T11:57:59+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=20688044"
        },
        {
          "card_id": "a01b45085f3fba9a467dea9b",
          "evidence_id": "hn:2eb0ac7352d539e9c3a974e4",
          "platform": "hackernews",
          "quote": "Would love to see support for TypeScript as well.",
          "retrieved_at": "2026-12-04T11:57:59+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=20688262"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Divjoy – React Codebase and UI Generator. Use case: Show HN: Divjoy – React Codebase and UI Generator"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "6267bd5c1b2ac7f2d9e5ff1d",
      "content_sha256": "41dc038b1977023a2406ea3475c9920c2922747b93b2bc3ee9789851e264f31e",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "6267bd5c1b2ac7f2d9e5ff1d",
          "evidence_id": "6267bd5c1b2ac7f2d9e5ff1d#521205b3733e8846",
          "platform": "github",
          "quote": "projectstorm/react-diagrams. a super simple, no-nonsense diagramming library written in react that just works",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/projectstorm/react-diagrams"
        },
        {
          "card_id": "6267bd5c1b2ac7f2d9e5ff1d",
          "evidence_id": "readme:f8369c81b0560790aa212092",
          "platform": "github",
          "quote": "A flow & process orientated diagramming library",
          "retrieved_at": "2026-12-04T11:38:14+00:00",
          "source": "github_readme",
          "url": "https://github.com/projectstorm/react-diagrams/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to projectstorm/react-diagrams. Use case: a super simple, no-nonsense diagramming library written in react that just works"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "76795b745693c59e5d70242b",
      "content_sha256": "bca7d4ad126bab89871aab45de8aedbbaf45d33ea251588fb2af832991eb8e83",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "76795b745693c59e5d70242b",
          "evidence_id": "hn-title-68bef0bdfadea8716f04ba93dd58535f1b0f630e8d640046a1127a18e3b4042f",
          "platform": "hackernews",
          "quote": "Show HN: Age 1.0 – Simple, modern and secure file encryption",
          "retrieved_at": "2026-12-04T11:58:01+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=28435613"
        },
        {
          "card_id": "76795b745693c59e5d70242b",
          "evidence_id": "hn:9e85445eeac865558a57c131",
          "platform": "hackernews",
          "quote": "The main thing that confuses me with age so far is it feels like there's no way to have private keys that are automatically detected and also encrypted on disk.",
          "retrieved_at": "2026-12-04T11:58:01+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=28436567"
        },
        {
          "card_id": "76795b745693c59e5d70242b",
          "evidence_id": "hn:eddc9e13b97d19cb40154dc6",
          "platform": "hackernews",
          "quote": "age has been an alternative plugin to gpg for transparent file encryption and decryption for the chezmoi dotfile manager for a couple of years now. age's CLI is so much nicer and easier to integrate than gpg's.",
          "retrieved_at": "2026-12-04T11:58:01+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=28436489"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "JavaScript",
            "CSS"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Age 1.0 – Simple, modern and secure file encryption. Use case: Show HN: Age 1.0 – Simple, modern and secure file encryption"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 1
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: lexical leads require human assessment; they do not establish a rubric score.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "9025e170955faa80155e238b",
      "content_sha256": "86bb4129e60f5d8dee808879affd3eee69ce598b4a062f81d008766769f73d1b",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "9025e170955faa80155e238b",
          "evidence_id": "9025e170955faa80155e238b#296e1cdd1fbd7a5d",
          "platform": "github",
          "quote": "APIs-guru/graphql-voyager. 🛰️ Represent any GraphQL API as an interactive graph",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/APIs-guru/graphql-voyager"
        },
        {
          "card_id": "9025e170955faa80155e238b",
          "evidence_id": "readme:a16b1bfdbebcc5211ae161a8",
          "platform": "github",
          "quote": "Represent any GraphQL API as an interactive graph.",
          "retrieved_at": "2026-12-04T11:38:16+00:00",
          "source": "github_readme",
          "url": "https://github.com/APIs-guru/graphql-voyager/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "JavaScript",
            "CSS"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to APIs-guru/graphql-voyager. Use case: 🛰️ Represent any GraphQL API as an interactive graph"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "69019ac11e141112ff4824ed",
      "content_sha256": "85fd31caf3f89de37df4d240c1734e93224e886c0e58a4b4261707fb83a46352",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "69019ac11e141112ff4824ed",
          "evidence_id": "hn-title-99e749112240c5e2194113a4133abbacfb3c56d3faf681084a3ef67fd2e4b38e",
          "platform": "hackernews",
          "quote": "Show HN: Using stylometry to find HN users with alternate accounts",
          "retrieved_at": "2026-12-04T11:58:06+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=33755016"
        },
        {
          "card_id": "69019ac11e141112ff4824ed",
          "evidence_id": "hn:3bf6128d04623b7f47ccd0ce",
          "platform": "hackernews",
          "quote": "Of the top ten accounts listed for my name two of them are me.",
          "retrieved_at": "2026-12-04T11:58:06+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=33755470"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Using stylometry to find HN users with alternate accounts. Use case: Show HN: Using stylometry to find HN users with alternate accounts"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "8227aa43fbfcc25ce405df4c",
      "content_sha256": "619589e746b336fcef77e88488ab8bd9715688d67c0fe28336178c1fd0eb2bb9",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "8227aa43fbfcc25ce405df4c",
          "evidence_id": "8227aa43fbfcc25ce405df4c#339bc50234ac05e2",
          "platform": "github",
          "quote": "DozenTwelve/Papermorph. An AI skill that turns books into animated, narrated, interactive web experiences",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/DozenTwelve/Papermorph"
        },
        {
          "card_id": "8227aa43fbfcc25ce405df4c",
          "evidence_id": "readme:d44709594d3a857a93a19c54",
          "platform": "github",
          "quote": "An agent skill that turns textbooks into narrated, interactive web lessons",
          "retrieved_at": "2026-12-04T11:38:18+00:00",
          "source": "github_readme",
          "url": "https://github.com/DozenTwelve/Papermorph/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to DozenTwelve/Papermorph. Use case: An AI skill that turns books into animated, narrated, interactive web experiences"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "a9b58dd8819bcec4d3c2fd71",
      "content_sha256": "f1f40f62a5b17992b067eaf181620c05847523af6dd1541331efde358e5672a2",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "a9b58dd8819bcec4d3c2fd71",
          "evidence_id": "hn-title-ba09e0d46093c70e65eddb375344f19f9af05a74366655db41b4bf496b7432bb",
          "platform": "hackernews",
          "quote": "Show HN: Tired of mobile games with IAP and ads, I made No-Bullshit Games",
          "retrieved_at": "2026-12-04T11:58:10+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=22063744"
        },
        {
          "card_id": "a9b58dd8819bcec4d3c2fd71",
          "evidence_id": "hn:8bbc81c358b3dcba882201ab",
          "platform": "hackernews",
          "quote": "only to realize most of them were an absolute horror show of IAPs and requiring internet connectivity for no apparent reason.",
          "retrieved_at": "2026-12-04T11:58:10+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=22064100"
        },
        {
          "card_id": "a9b58dd8819bcec4d3c2fd71",
          "evidence_id": "hn:ca6166587346363fb6836421",
          "platform": "hackernews",
          "quote": "It took me almost an hour to find a bullshit-free solitaire game in the Play Store. It took exactly 3 seconds here.",
          "retrieved_at": "2026-12-04T11:58:10+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=22064102"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Tired of mobile games with IAP and ads, I made No-Bullshit Games. Use case: Show HN: Tired of mobile games with IAP and ads, I made No-Bullshit Games"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "f91e9ff51b07c24a1a08c828",
      "content_sha256": "f6324cbe767c0a4edae2139ff9e56f19ef5c2825e2e79b48f7992f9f83bbe131",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:yc_oss_directory"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "f91e9ff51b07c24a1a08c828",
          "evidence_id": "yc-directory-30a50d47b427d11ef51499b1a14a029fb81ffc1e616b7197a083bb5932534fea",
          "platform": "yc",
          "quote": "Profig provides transcriptions, call tracking, voice broadcasting, CRM integration and other custom features to businesses.",
          "retrieved_at": "2026-12-04T19:17:05+00:00",
          "source": "yc_oss_directory",
          "url": "https://yc-oss.github.io/api/companies/all.json"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Profig. Use case: The phone system for businesses. Manage everything from your company…"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "d176e23f421072292741939f",
      "content_sha256": "8f3e6858e38577913d0d6aeed9d17813aa58b494d2e56dab3301bb682082c3a1",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "d176e23f421072292741939f",
          "evidence_id": "d176e23f421072292741939f#e482edbc3080d779",
          "platform": "github",
          "quote": "jyguyomarch/awesome-productivity. A curated list of delightful productivity resources.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/jyguyomarch/awesome-productivity"
        },
        {
          "card_id": "d176e23f421072292741939f",
          "evidence_id": "readme:67f86a5918c4b0bce8cc2439",
          "platform": "github",
          "quote": "> A curated list of delightful productivity resources.",
          "retrieved_at": "2026-12-04T11:38:20+00:00",
          "source": "github_readme",
          "url": "https://github.com/jyguyomarch/awesome-productivity/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to jyguyomarch/awesome-productivity. Use case: A curated list of delightful productivity resources."
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "98e79efd076c7ac15773f00b",
      "content_sha256": "25c74f2ef6416140b4c8b84f48f41be2785804e79a88bf8bf422d38c50105c55",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "98e79efd076c7ac15773f00b",
          "evidence_id": "hn-title-2194854c1e3273dc3ec895b66341472e8807bcf5d6b33772e224f3d6b395cfb7",
          "platform": "hackernews",
          "quote": "Show HN: Tetris, but the blocks are ARM instructions that execute in the browser",
          "retrieved_at": "2026-12-04T11:58:12+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=37083309"
        },
        {
          "card_id": "98e79efd076c7ac15773f00b",
          "evidence_id": "hn:9cda9e95d0df585b8420b5ea",
          "platform": "hackernews",
          "quote": "When opening the help menu, it wasn't obvious how to close it (I think the only way is by pressing '?')",
          "retrieved_at": "2026-12-04T11:58:12+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=37083678"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "JavaScript",
            "CSS"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Tetris, but the blocks are ARM instructions that execute in the browser. Use case: Show HN: Tetris, but the blocks are ARM instructions that execute in the browser"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "0530a18bee8ce2fff3b9f4a5",
      "content_sha256": "47b3d992007ec3e82dd76be81ff4034fcf40457c8b898f951cdc4c2bf7e0f8f3",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "0530a18bee8ce2fff3b9f4a5",
          "evidence_id": "0530a18bee8ce2fff3b9f4a5#55e4ee33cae2dab0",
          "platform": "github",
          "quote": "AhmadHassan-BTed/Jantt. Free, open-source Gantt charts and roadmaps with built-in AI. No code, no paywalls: plan timelines, Kanban, dependencies, and budgets offline or in free cloud rooms, import/export MS Project and P6, or embed in React, Vue, Svelte, Python, and MCP.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/AhmadHassan-BTed/Jantt"
        },
        {
          "card_id": "0530a18bee8ce2fff3b9f4a5",
          "evidence_id": "readme:5e9ca561ba3639ce284803fc",
          "platform": "github",
          "quote": "Create Interactive Gantt Charts with AI: No Code Required.",
          "retrieved_at": "2026-12-04T11:38:23+00:00",
          "source": "github_readme",
          "url": "https://github.com/AhmadHassan-BTed/Jantt/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "JavaScript",
            "CSS"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to AhmadHassan-BTed/Jantt. Use case: Free, open-source Gantt charts and roadmaps with built-in AI. No code, no paywalls: plan timelines, Kanban, dependencies, and budgets offline or in free cloud rooms, import/export MS Project and P6, or embed in React, Vue, Svelte, Python, and MCP."
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "27b94ab296d40ed22e25cfa3",
      "content_sha256": "13ad67674d0127e20df003f04478a15a0d994d7ac99f0d48428a7fab02132870",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "27b94ab296d40ed22e25cfa3",
          "evidence_id": "hn-title-d72957a76bad3437a03bd1627fe8eafa7c524c843ded26e15c3fae63516babeb",
          "platform": "hackernews",
          "quote": "Show HN: Coding Font – A game to find your favorite coding font",
          "retrieved_at": "2026-12-04T11:58:14+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=29010443"
        },
        {
          "card_id": "27b94ab296d40ed22e25cfa3",
          "evidence_id": "hn:3cac86604f5200b4fcccb4de",
          "platform": "hackernews",
          "quote": "making all the text in the code regions extremely blurry.",
          "retrieved_at": "2026-12-04T11:58:14+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=29011344"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Coding Font – A game to find your favorite coding font. Use case: Show HN: Coding Font – A game to find your favorite coding font"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "ee6bbbbf3398e23a370df1d7",
      "content_sha256": "67921f346fd542d14707b6f423bc4d4268a8a9e33407a1f0d88785f008877500",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "ee6bbbbf3398e23a370df1d7",
          "evidence_id": "ee6bbbbf3398e23a370df1d7#a4662f3990304914",
          "platform": "github",
          "quote": "mergisi/awesome-openclaw-agents. 197 production-ready AI agent templates for OpenClaw. SOUL.md configs across 24 categories. Submit yours!",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/mergisi/awesome-openclaw-agents"
        },
        {
          "card_id": "ee6bbbbf3398e23a370df1d7",
          "evidence_id": "readme:d665de15705facf61aa55e91",
          "platform": "github",
          "quote": "> A curated collection of **197 production-ready AI agent templates** for the OpenClaw ecosystem. Every template is a copy-paste ready `SOUL.md` file.",
          "retrieved_at": "2026-12-04T11:38:25+00:00",
          "source": "github_readme",
          "url": "https://github.com/mergisi/awesome-openclaw-agents/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to mergisi/awesome-openclaw-agents. Use case: 197 production-ready AI agent templates for OpenClaw. SOUL.md configs across 24 categories. Submit yours!"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "eee0fb20753ddabec94629e8",
      "content_sha256": "39cec93aafdf9e78bf4d35d2ee23aa007a91d13b05bf19bb25bf705307a6fb2a",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "eee0fb20753ddabec94629e8",
          "evidence_id": "hn-title-c021b5397bc44eb9b5c549abc8be3b61e9ff4a786eb61bcdcb86c66d993f87fa",
          "platform": "hackernews",
          "quote": "Show HN: A simple, fast and user-friendly alternative to find, written in Rust",
          "retrieved_at": "2026-12-04T11:58:17+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=15429390"
        },
        {
          "card_id": "eee0fb20753ddabec94629e8",
          "evidence_id": "hn:fbbbd7e4f5d63fecd6966073",
          "platform": "hackernews",
          "quote": "My main usecase for find is not only finding files, but to do actions on them through -exec.",
          "retrieved_at": "2026-12-04T11:58:17+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=15429497"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to A simple, fast and user-friendly alternative to find, written in Rust. Use case: Show HN: A simple, fast and user-friendly alternative to find, written in Rust"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 1
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: lexical leads require human assessment; they do not establish a rubric score.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "1afbf4234f4ec00088a3b15d",
      "content_sha256": "98e52f33f8def52e0753fd4e09159b3f857266f009b9e1237200d59fd8177c50",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "1afbf4234f4ec00088a3b15d",
          "evidence_id": "hn-title-7fc01f93b3dfca93b7918d245a1d1a60844238f52cd862268c722c44b067e5ee",
          "platform": "hackernews",
          "quote": "Show HN: I taught my little brother JS, and he made this videogame in a week",
          "retrieved_at": "2026-12-04T11:58:21+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=18866500"
        },
        {
          "card_id": "1afbf4234f4ec00088a3b15d",
          "evidence_id": "hn:fffebc53b2e60ef35860cc0c",
          "platform": "hackernews",
          "quote": "Only criticism I would say is to add some directions if possible, even though for most people it's common sense it took me a little while to figure out I needed to use my keyboard :P.",
          "retrieved_at": "2026-12-04T11:58:21+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=18867327"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to I taught my little brother JS, and he made this videogame in a week. Use case: Show HN: I taught my little brother JS, and he made this videogame in a week"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "efc6a4dc80c6f06242e8475f",
      "content_sha256": "a46e3d55237a55beb90a3d031b7ba6f285968186b8ac3b79f9bd00e18d35b5fd",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "efc6a4dc80c6f06242e8475f",
          "evidence_id": "efc6a4dc80c6f06242e8475f#df8d5df4346372d0",
          "platform": "github",
          "quote": "EbTech/rust-algorithms. Common data structures and algorithms in Rust",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/EbTech/rust-algorithms"
        },
        {
          "card_id": "efc6a4dc80c6f06242e8475f",
          "evidence_id": "readme:f6828490e7fad9d67e91bbdb",
          "platform": "github",
          "quote": "A collection of classic data structures and algorithms",
          "retrieved_at": "2026-12-04T11:38:27+00:00",
          "source": "github_readme",
          "url": "https://github.com/EbTech/rust-algorithms/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "JavaScript",
            "CSS"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to EbTech/rust-algorithms. Use case: Common data structures and algorithms in Rust"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "0fc6a360053b52a7c493344a",
      "content_sha256": "6b6619f6ace74dcd8c722e1abcadb9e2b6f060a10cb3ed599003faaa651af6a8",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "0fc6a360053b52a7c493344a",
          "evidence_id": "hn-title-f9dda4c37549117878c4cc033cca8fafd0d61befe6757f90cfd5258b8c3869c4",
          "platform": "hackernews",
          "quote": "Show HN: Angeldust – a fast and efficient video game",
          "retrieved_at": "2026-12-04T11:58:23+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=21858226"
        },
        {
          "card_id": "0fc6a360053b52a7c493344a",
          "evidence_id": "hn:ec1399a508d17978f2ded1be",
          "platform": "hackernews",
          "quote": "Tried registering, but the password input in the Android app doesn't support pasting text",
          "retrieved_at": "2026-12-04T11:58:23+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=21858504"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "JavaScript",
            "CSS"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Angeldust – a fast and efficient video game. Use case: Show HN: Angeldust – a fast and efficient video game"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "08ce16a1b769f1990b038acb",
      "content_sha256": "72a20ecf60f756db148082e57dd04671e226c0b7d1d9e28f6ff7e6096179ab9c",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "08ce16a1b769f1990b038acb",
          "evidence_id": "08ce16a1b769f1990b038acb#620deef6a92a031e",
          "platform": "github",
          "quote": "navidrome/navidrome. 🎧 Your Personal Streaming Service",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/navidrome/navidrome"
        },
        {
          "card_id": "08ce16a1b769f1990b038acb",
          "evidence_id": "readme:d18d9838604da2ee24ce42d1",
          "platform": "github",
          "quote": "Navidrome is an open source web-based music collection server and streamer.",
          "retrieved_at": "2026-12-04T11:38:29+00:00",
          "source": "github_readme",
          "url": "https://github.com/navidrome/navidrome/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to navidrome/navidrome. Use case: 🎧 Your Personal Streaming Service"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "e84b79a7b303d2383d37e8e0",
      "content_sha256": "1e2366e99de3f7c22ad7cd20b6d88de887d8ee94f15ab94a1e31f526d5c5f436",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:yc"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "e84b79a7b303d2383d37e8e0",
          "evidence_id": "e84b79a7b303d2383d37e8e0#1e84bbfa9d18a47f",
          "platform": "yc",
          "quote": "Brace. Backlift allows front-end only developers to build entire websites…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/brace"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Brace. Use case: Backlift allows front-end only developers to build entire websites…"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "88789f3840a7def9dd27fd4a",
      "content_sha256": "76abf376ebc5996b45abe83451c5d6fda687c2d5b7f90938547476c261b06bba",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "88789f3840a7def9dd27fd4a",
          "evidence_id": "hn-title-771cb42f0e34da778687ac4f8b8bb94545c35fb99939685dfe691b6e631c685e",
          "platform": "hackernews",
          "quote": "Show HN: I've built a C# IDE, Runtime, and AppStore inside Excel",
          "retrieved_at": "2026-12-04T11:58:26+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=34516366"
        },
        {
          "card_id": "88789f3840a7def9dd27fd4a",
          "evidence_id": "hn:d899d768006f77dedb7b5074",
          "platform": "hackernews",
          "quote": "Looks great, will give it a try (as a fellow Excel developer). One small point: on your webpage the \"Try QueryStorm out\" button on the \"Start a free trial\" panel just points to: https://querystorm.com/csharp-in-excel/ rather than the generate key page.",
          "retrieved_at": "2026-12-04T11:58:26+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=34516930"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to I've built a C# IDE, Runtime, and AppStore inside Excel. Use case: Show HN: I've built a C# IDE, Runtime, and AppStore inside Excel"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "3afb5a3ba3b5911d0396c9fc",
      "content_sha256": "e7b1438daa4b37151c64043f272e2825b0db12e82853acf5d20c7f19603f8d96",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "3afb5a3ba3b5911d0396c9fc",
          "evidence_id": "3afb5a3ba3b5911d0396c9fc#d859ac39791e59f7",
          "platform": "github",
          "quote": "gradio-app/gradio. Build and share delightful machine learning apps, all in Python. 🌟 Star to support our work!",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/gradio-app/gradio"
        },
        {
          "card_id": "3afb5a3ba3b5911d0396c9fc",
          "evidence_id": "readme:cfff8b8740ca4cd15f845743",
          "platform": "github",
          "quote": "Gradio: Build Machine Learning Web Apps — in Python",
          "retrieved_at": "2026-12-04T11:38:31+00:00",
          "source": "github_readme",
          "url": "https://github.com/gradio-app/gradio/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "JavaScript",
            "CSS"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to gradio-app/gradio. Use case: Build and share delightful machine learning apps, all in Python. 🌟 Star to support our work!"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 2
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: lexical leads require human assessment; they do not establish a rubric score.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "6269fe07ce9dfeb16fc7ee7b",
      "content_sha256": "ae9ccbee2703e1cfa18f16b606f722eb8c7b26d98600aafaa4b5deb0e3282654",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "6269fe07ce9dfeb16fc7ee7b",
          "evidence_id": "6269fe07ce9dfeb16fc7ee7b#3996e7a169f4b53a",
          "platform": "github",
          "quote": "richardtop/CalendarKit. Calendar for Apple platforms in Swift",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/richardtop/CalendarKit"
        },
        {
          "card_id": "6269fe07ce9dfeb16fc7ee7b",
          "evidence_id": "readme:802dbc0a2117b467abe9f2c5",
          "platform": "github",
          "quote": "CalendarKit** is a Swift calendar UI library for iOS and Mac Catalyst.",
          "retrieved_at": "2026-12-04T11:38:34+00:00",
          "source": "github_readme",
          "url": "https://github.com/richardtop/CalendarKit/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to richardtop/CalendarKit. Use case: Calendar for Apple platforms in Swift"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "24103d9a20f192c40acbd4b9",
      "content_sha256": "a69882a72700a178d70b608e6d807e6c45625385e253d03e1381e0d17baf11b9",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "24103d9a20f192c40acbd4b9",
          "evidence_id": "hn-title-09b8c658bda2cc655cbbf31e417637ed4c04c6e3c86df08b3d69e73136892245",
          "platform": "hackernews",
          "quote": "Show HN: DevFreeBooks – A collection of free books for developers",
          "retrieved_at": "2026-12-04T11:59:00+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=12909967"
        },
        {
          "card_id": "24103d9a20f192c40acbd4b9",
          "evidence_id": "hn:a5c2d02af37723ab7ee139ea",
          "platform": "hackernews",
          "quote": "I would suggest making submitting a book easier through an online form, though. The process of forking, editing a raw JSON file, and submitting a pull request seems a little primitive, and has a high cost to those who want to contribute.",
          "retrieved_at": "2026-12-04T11:59:00+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=12910182"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to DevFreeBooks – A collection of free books for developers. Use case: Show HN: DevFreeBooks – A collection of free books for developers"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "bd16c28e5911923fad6e9da1",
      "content_sha256": "6e71b05e0108c789ee640d3f7c2a9a81d749e42e6da36c556fe2607524e920e0",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "bd16c28e5911923fad6e9da1",
          "evidence_id": "bd16c28e5911923fad6e9da1#bc6f18e0cc3acb7a",
          "platform": "github",
          "quote": "ddddxxx/LyricsX. 🎶 Ultimate lyrics app for macOS.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/ddddxxx/LyricsX"
        },
        {
          "card_id": "bd16c28e5911923fad6e9da1",
          "evidence_id": "readme:c55abe940834ba880f459752",
          "platform": "github",
          "quote": "Ultimate lyrics app for macOS.",
          "retrieved_at": "2026-12-04T11:38:36+00:00",
          "source": "github_readme",
          "url": "https://github.com/ddddxxx/LyricsX/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to ddddxxx/LyricsX. Use case: 🎶 Ultimate lyrics app for macOS."
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "883cd4fe9782d8d1c290b4f3",
      "content_sha256": "2d00149ac4a4db0f6e6f111c67d2e61d0d7df150ab06b906347750f07e17777c",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "883cd4fe9782d8d1c290b4f3",
          "evidence_id": "hn-title-6dd31cfa5dfae01db9266b077d6ec8b5a879fe9f63e5af317a7bb6ad76fcdc62",
          "platform": "hackernews",
          "quote": "Show HN: 1,900 remote company profiles with tech stacks and employee benefits",
          "retrieved_at": "2026-12-04T11:59:07+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=31335904"
        },
        {
          "card_id": "883cd4fe9782d8d1c290b4f3",
          "evidence_id": "hn:a4b3f68888b62a6aec869cd2",
          "platform": "hackernews",
          "quote": "the listing for the company I work for has a wildly inaccurate tech stack",
          "retrieved_at": "2026-12-04T11:59:07+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=31336232"
        },
        {
          "card_id": "883cd4fe9782d8d1c290b4f3",
          "evidence_id": "hn:862e9b1d678c2ba929c849bc",
          "platform": "hackernews",
          "quote": "I almost built a slightly similar website as a side project, but never found the time to actually do it. The idea was similar (to include the tech stack and benefits), but I was going to focus entirely on work culture and communication as the differentiator to other job boards. I never could figure out how I'd get companies to be up front and honest about that information.",
          "retrieved_at": "2026-12-04T11:59:07+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=31336269"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to 1,900 remote company profiles with tech stacks and employee benefits. Use case: Show HN: 1,900 remote company profiles with tech stacks and employee benefits"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "44de8504b165cce3425266b9",
      "content_sha256": "0a7b9bf8c75afd0066b92f350331da30c9bbf3d368b0d0b02a3c2755fdf8d87d",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "44de8504b165cce3425266b9",
          "evidence_id": "44de8504b165cce3425266b9#515e10ab874bab9e",
          "platform": "github",
          "quote": "ThasianX/ElegantCalendar. The elegant full screen calendar missed in SwiftUI.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/ThasianX/ElegantCalendar"
        },
        {
          "card_id": "44de8504b165cce3425266b9",
          "evidence_id": "readme:f0c522ce39fbf2448204e824",
          "platform": "github",
          "quote": "ElegantCalendar is an efficient and customizable full screen calendar written in SwiftUI.",
          "retrieved_at": "2026-12-04T11:38:38+00:00",
          "source": "github_readme",
          "url": "https://github.com/ThasianX/ElegantCalendar/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "JavaScript",
            "CSS"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to ThasianX/ElegantCalendar. Use case: The elegant full screen calendar missed in SwiftUI."
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "ec1b18ff8d50697697441200",
      "content_sha256": "339b281e39f52142361397ff94aa653154acf6ae04ce3f73f772f94bc9559f04",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "ec1b18ff8d50697697441200",
          "evidence_id": "hn-title-29c3c571b0bf24c57c9085c9199b42a975d5976bc9f45fe3ee732a206a332c37",
          "platform": "hackernews",
          "quote": "Show HN: I made a SQL game to help people learn / challenge their skills",
          "retrieved_at": "2026-12-04T11:59:13+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=35665142"
        },
        {
          "card_id": "ec1b18ff8d50697697441200",
          "evidence_id": "hn:f7756a7870fa4bb151796531",
          "platform": "hackernews",
          "quote": "the CSS is a bit janky with multiple scrollbars at least on Firefox.",
          "retrieved_at": "2026-12-04T11:59:13+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=35665505"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "JavaScript",
            "CSS"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to I made a SQL game to help people learn / challenge their skills. Use case: Show HN: I made a SQL game to help people learn / challenge their skills"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "d82ef3602a59d1c4dc9ea117",
      "content_sha256": "f4bc3f7d76b76debee806f4884f41aa099432d904fe1ecea5b230176dd736167",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "d82ef3602a59d1c4dc9ea117",
          "evidence_id": "d82ef3602a59d1c4dc9ea117#4ffeb49dd834b756",
          "platform": "github",
          "quote": "espanso/espanso. A Privacy-first, Cross-platform Text Expander written in Rust",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/espanso/espanso"
        },
        {
          "card_id": "d82ef3602a59d1c4dc9ea117",
          "evidence_id": "readme:75eae9170a5fe388dfe9ff1e",
          "platform": "github",
          "quote": "> *A cross-platform Text Expander written in Rust*",
          "retrieved_at": "2026-12-04T11:38:40+00:00",
          "source": "github_readme",
          "url": "https://github.com/espanso/espanso/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to espanso/espanso. Use case: A Privacy-first, Cross-platform Text Expander written in Rust"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 1
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: lexical leads require human assessment; they do not establish a rubric score.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "5e70155ac6720dfd27a928e1",
      "content_sha256": "5ccd2f946e83539756166b53088f48a785032cc9caee528a375280f0012345cb",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "5e70155ac6720dfd27a928e1",
          "evidence_id": "hn-title-a6aaedc53da7a604057f190c088a8d303f484a984a99170d63f12227ac555963",
          "platform": "hackernews",
          "quote": "Show HN: I built an app for when I talk too much in online meetings",
          "retrieved_at": "2026-12-04T11:59:22+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=32095592"
        },
        {
          "card_id": "5e70155ac6720dfd27a928e1",
          "evidence_id": "hn:38f439a3ee22e75753cc1605",
          "platform": "hackernews",
          "quote": "Sounds like a great idea. Just an idea for another feature: a word counter. I tend to often use words like \"um\" when I'm nervous. Good look on your product :)",
          "retrieved_at": "2026-12-04T11:59:22+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=32097406"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to I built an app for when I talk too much in online meetings. Use case: Show HN: I built an app for when I talk too much in online meetings"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "b8a1dc57df5dd5b300bf7836",
      "content_sha256": "bb591afe9aff10465c87f353ac0c78eaa3c51cb87a0ca121257d5776149ff6a1",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "b8a1dc57df5dd5b300bf7836",
          "evidence_id": "b8a1dc57df5dd5b300bf7836#72fc5de2a17f1c24",
          "platform": "github",
          "quote": "super-productivity/super-productivity. A to-do list, time tracker and daily planner for focused personal work. Private, offline-first and open source.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/super-productivity/super-productivity"
        },
        {
          "card_id": "b8a1dc57df5dd5b300bf7836",
          "evidence_id": "readme:6a17020cd69e4994879cc4c1",
          "platform": "github",
          "quote": "A to-do list, time tracker and daily planner for focused personal work. Private, offline-first and open source.",
          "retrieved_at": "2026-12-04T11:38:42+00:00",
          "source": "github_readme",
          "url": "https://github.com/super-productivity/super-productivity/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to super-productivity/super-productivity. Use case: A to-do list, time tracker and daily planner for focused personal work. Private, offline-first and open source."
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "5ed65c2a2d8545b51ce81dc0",
      "content_sha256": "80196634cf5ee7810b87e364c72aa680f06888cdc40c94efede190502cbd9e70",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "5ed65c2a2d8545b51ce81dc0",
          "evidence_id": "hn-title-b2729d3244244ab9d90b9c5fb6ee3564d38a81fa635283f012af315889d5ec6b",
          "platform": "hackernews",
          "quote": "Show HN: Puck – Open-source visual editor for React",
          "retrieved_at": "2026-12-04T11:59:33+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=37391848"
        },
        {
          "card_id": "5ed65c2a2d8545b51ce81dc0",
          "evidence_id": "hn:09d9e8210d0c19d079249119",
          "platform": "hackernews",
          "quote": "Awesome. I've literally been tasked with building something exactly like this, and it's a pain in the ass nothing exists like this for Vue so I have to do it from scratch. I plan to make it more like builder.io/demo however where CSS can be arbitrary, that way basic landing pages can be built. Do you have any tips of things you wish you did differently, or what was more painful than you expected, as well as anything that might help in this?",
          "retrieved_at": "2026-12-04T11:59:33+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=37392041"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Puck – Open-source visual editor for React. Use case: Show HN: Puck – Open-source visual editor for React"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "1f47a227e8c86c0e3ac0bae3",
      "content_sha256": "7d384831847d44eebc2e83d830f5299bcca123e512f58e6e0d1431a7bda72b98",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "1f47a227e8c86c0e3ac0bae3",
          "evidence_id": "1f47a227e8c86c0e3ac0bae3#b4cdaff1e0368141",
          "platform": "github",
          "quote": "muraee/Horizontal-Calendar. A material horizontal calendar view for Android based on RecyclerView",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/muraee/Horizontal-Calendar"
        },
        {
          "card_id": "1f47a227e8c86c0e3ac0bae3",
          "evidence_id": "readme:dd8358ad3a8864f74fd2f5d1",
          "platform": "github",
          "quote": "A material horizontal calendar view for Android based on `RecyclerView`.",
          "retrieved_at": "2026-12-04T11:38:45+00:00",
          "source": "github_readme",
          "url": "https://github.com/muraee/Horizontal-Calendar/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "JavaScript",
            "CSS"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to muraee/Horizontal-Calendar. Use case: A material horizontal calendar view for Android based on RecyclerView"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "1a9b58e220b07943d5928bd8",
      "content_sha256": "09d8349bce15f25c5696cd5801d44a032c7c41c8e46f496471c2b7fdda68affc",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "1a9b58e220b07943d5928bd8",
          "evidence_id": "hn-title-1eacdc401df35b55ae90ff588cc937e506e7ea15690db6a19066593019064df1",
          "platform": "hackernews",
          "quote": "Show HN: Fruits and vegetables in season in your zip code",
          "retrieved_at": "2026-12-04T11:59:44+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=15739744"
        },
        {
          "card_id": "1a9b58e220b07943d5928bd8",
          "evidence_id": "hn:1c1f415e19e49c1ea3d52b1c",
          "platform": "hackernews",
          "quote": "No, not quite accurate -- the only results it returned are apples and cherries. Apples are 100% correct. Cherries are not. And there are a plethora of squashes and pumpkins recently harvested, as we just had our first frost last week, so the list is clearly incomplete.",
          "retrieved_at": "2026-12-04T11:59:44+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=15740230"
        },
        {
          "card_id": "1a9b58e220b07943d5928bd8",
          "evidence_id": "hn:ef174cc485418dd1335bfdaf",
          "platform": "hackernews",
          "quote": "I put in my Southern Indiana zip code and got 12 results back. Only one was actually anywhere near my zipcode (or even in my state). The rest were anywhere from 200 - 500 miles away.",
          "retrieved_at": "2026-12-04T11:59:44+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=15740234"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Fruits and vegetables in season in your zip code. Use case: Show HN: Fruits and vegetables in season in your zip code"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "1779075cf5173d4619892efc",
      "content_sha256": "4822c1827b47292bf36720e6aa7aeedd98a7acb5169c3e996c877b4229d793eb",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "1779075cf5173d4619892efc",
          "evidence_id": "1779075cf5173d4619892efc#2bd260cc81a14c4e",
          "platform": "github",
          "quote": "neuronetio/gantt-schedule-timeline-calendar. Gantt Gantt Gantt Timeline Schedule Calendar [ javascript gantt, js gantt, projects gantt, timeline, scheduler, gantt timeline, reservation timeline, react gantt, angular gantt, vue gantt, svelte gantt, booking manager ]",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/neuronetio/gantt-schedule-timeline-calendar"
        },
        {
          "card_id": "1779075cf5173d4619892efc",
          "evidence_id": "readme:583aeff01ce50798fccfa85b",
          "platform": "github",
          "quote": "Gantt, schedule, timeline and calendar components all in one!",
          "retrieved_at": "2026-12-04T11:38:47+00:00",
          "source": "github_readme",
          "url": "https://github.com/neuronetio/gantt-schedule-timeline-calendar/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to neuronetio/gantt-schedule-timeline-calendar. Use case: Gantt Gantt Gantt Timeline Schedule Calendar [ javascript gantt, js gantt, projects gantt, timeline, scheduler, gantt timeline, reservation timeline, react gantt, angular gantt, vue gantt, svelte gantt, booking manager ]"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "b544b7b74fd3e16522764ab1",
      "content_sha256": "d2275571b5d37ae349f8172470614317406a784229639f944d84885f9c6d21f3",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "b544b7b74fd3e16522764ab1",
          "evidence_id": "hn-title-84636342e7e8f87e8a21fc556985b06da37eb81d24c9a098f0762f1babcc9bd0",
          "platform": "hackernews",
          "quote": "Show HN: Learn how WebRTC actually works. A book on the protocols, not just APIs",
          "retrieved_at": "2026-12-04T11:59:55+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=24323589"
        },
        {
          "card_id": "b544b7b74fd3e16522764ab1",
          "evidence_id": "hn:6c0896ddd5954cc89bfbb28f",
          "platform": "hackernews",
          "quote": "I remember working on a simple peer-peer chat using WebRTC [1] and it took me a long time to actually grok what the whole protocol was and how it worked, even with off-the-shelf libraries available. This would have saved me so much time!",
          "retrieved_at": "2026-12-04T11:59:55+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=24324314"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Learn how WebRTC actually works. A book on the protocols, not just APIs. Use case: Show HN: Learn how WebRTC actually works. A book on the protocols, not just APIs"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "909a844133fc2ff934dc5311",
      "content_sha256": "4cbc7b04f706f4f791ecb2eb5dc7c746bcc45513450ae68214a51cddb7b40e05",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:yc_oss_directory"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "909a844133fc2ff934dc5311",
          "evidence_id": "yc-directory-f16af9e522f663307b5d54ff704638613a5895279a22293656457a18f8c68c98",
          "platform": "yc",
          "quote": "Training patients and their families with health skills",
          "retrieved_at": "2026-12-04T19:17:05+00:00",
          "source": "yc_oss_directory",
          "url": "https://yc-oss.github.io/api/companies/all.json"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to Noora Health. Use case: Training patients and their families with health skills"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 1
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: lexical leads require human assessment; they do not establish a rubric score.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "daf39a3724980637b3c9acd8",
      "content_sha256": "554ff99c889e4143f1e34295b5e43bc2c67adb3a2252d01b18295c8f8d5f69d5",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "daf39a3724980637b3c9acd8",
          "evidence_id": "daf39a3724980637b3c9acd8#2c28d39d1ccef520",
          "platform": "github",
          "quote": "O365/python-o365. A simple python library to interact with Microsoft Graph and Office 365 API",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/O365/python-o365"
        },
        {
          "card_id": "daf39a3724980637b3c9acd8",
          "evidence_id": "readme:fc18e15c74ca1a03d20848ee",
          "platform": "github",
          "quote": "This project aims to make interacting with the Microsoft api, and related apis, easy to do in a Pythonic way.",
          "retrieved_at": "2026-12-04T11:38:49+00:00",
          "source": "github_readme",
          "url": "https://github.com/O365/python-o365/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "JavaScript",
            "CSS"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to O365/python-o365. Use case: A simple python library to interact with Microsoft Graph and Office 365 API"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "cbb9d49773e14c29bafb3893",
      "content_sha256": "50b6b755e9e7cd4805d49c25a6321cb50c2ce678b113332f1c317f3a21535ea2",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:hackernews",
        "source:hackernews_comment"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "cbb9d49773e14c29bafb3893",
          "evidence_id": "hn-title-6e8d0400a4ba62b9dd50c8896871aaa11134b6cf4bbc62337c8adaa234ced70c",
          "platform": "hackernews",
          "quote": "Show HN: HyperDX – open-source dev-friendly Datadog alternative",
          "retrieved_at": "2026-12-04T11:59:58+00:00",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=37558357"
        },
        {
          "card_id": "cbb9d49773e14c29bafb3893",
          "evidence_id": "hn:509fd6c1d0bc63c9e5b5cab3",
          "platform": "hackernews",
          "quote": "This looks really promising, will definitely look into using this for a project i'm working on! Btw I've used both datadog and newrelic in large-scale production apps and for the costs I still am not very impressed by the dx/ux. If hyperdx can undercut price and deliver parity features/dx (or above) i can easily see this doing well in the market. Good luck!",
          "retrieved_at": "2026-12-04T11:59:58+00:00",
          "source": "hackernews_comment",
          "url": "https://news.ycombinator.com/item?id=37559385"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Python",
            "SQL"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to HyperDX – open-source dev-friendly Datadog alternative. Use case: Show HN: HyperDX – open-source dev-friendly Datadog alternative"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 1
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: lexical leads require human assessment; they do not establish a rubric score.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "3d611ddbe2f5cf242fc2797b",
      "content_sha256": "21396fd89ee2c12e567289296d6735c1f7fa53b402f7fa260bd69105e387bdc2",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0",
        "source:github",
        "source:github_readme"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "3d611ddbe2f5cf242fc2797b",
          "evidence_id": "3d611ddbe2f5cf242fc2797b#a54486b275885b30",
          "platform": "github",
          "quote": "NorthwoodsSoftware/GoJS. JavaScript diagramming library for interactive flowcharts, org charts, design tools, planning tools, visual languages.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/NorthwoodsSoftware/GoJS"
        },
        {
          "card_id": "3d611ddbe2f5cf242fc2797b",
          "evidence_id": "readme:2a9925de0357989d062d5075",
          "platform": "github",
          "quote": "is a JavaScript and TypeScript library for creating and manipulating diagrams, charts, and graphs.",
          "retrieved_at": "2026-12-04T11:38:51+00:00",
          "source": "github_readme",
          "url": "https://github.com/NorthwoodsSoftware/GoJS/blob/HEAD/README.md"
        }
      ],
      "idea": {
        "profile": {
          "hours_per_week": 8,
          "profile_version": 1,
          "skills": [
            "Java",
            "Docker"
          ],
          "team_size": 1,
          "user_id": "student",
          "weeks_available": 6
        },
        "text": "Prototype an alternative to NorthwoodsSoftware/GoJS. Use case: JavaScript diagramming library for interactive flowcharts, org charts, design tools, planning tools, visual languages."
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, checks and citations

#### Score 1

    {
      "confidence": 0.0,
      "dimension": "demand_pain",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 2

    {
      "confidence": 0.0,
      "dimension": "competition",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on competition: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 3

    {
      "confidence": 0.0,
      "dimension": "differentiation",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 4

    {
      "confidence": 0.0,
      "dimension": "feasibility",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on feasibility: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 5

    {
      "confidence": 0.0,
      "dimension": "risk",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on risk: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Score 6

    {
      "confidence": 0.0,
      "dimension": "learning",
      "evidence_ids": [],
      "features": {
        "lexical_lead_count": 0
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on learning: no dimension-specific evidence was identified.",
      "rubric_version": "rubric-v1",
      "score": 0.0
    }

Check score, reason, confidence, checks and cited evidence: __________

#### Other answer fields

    {
      "fallback_used": false
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

