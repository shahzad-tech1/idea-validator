# Human review packet: test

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
      "example_id": "7dcc57183cb42af96488bfec",
      "content_sha256": "dcb106a737a568937e9893733415f17081a096abe2c1de0e8ba81a6d8270ddb9",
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
          "card_id": "7dcc57183cb42af96488bfec",
          "evidence_id": "7dcc57183cb42af96488bfec#50ae09b9152e9888",
          "platform": "yc",
          "quote": "True Link. Financial Services for Financial Caregivers.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/true-link"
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
        "text": "Prototype an alternative to True Link. Use case: Financial Services for Financial Caregivers."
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
      "example_id": "32551244439cfeb8b9a72b3c",
      "content_sha256": "6c26c7544c7a679eeb4733595a871b1d49fce9cd6efc082df3b1afc17d280cd3",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "32551244439cfeb8b9a72b3c",
          "evidence_id": "32551244439cfeb8b9a72b3c#d6b7818bcf0ebe28",
          "platform": "github",
          "quote": "penrose/penrose. Create beautiful diagrams just by typing notation in plain text.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/penrose/penrose"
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
        "text": "Prototype an alternative to penrose/penrose. Use case: Create beautiful diagrams just by typing notation in plain text."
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
      "example_id": "8b1677c069a2e58c70a81866",
      "content_sha256": "a5ce38b7ca35cd8355d7f8a720a0f1eea07cb3e8d6a30b7ea39db56a2d1ab570",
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
        "source:hackernews"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "8b1677c069a2e58c70a81866",
          "evidence_id": "8b1677c069a2e58c70a81866#6b257e1eaf31420e",
          "platform": "hackernews",
          "quote": "A Dalle-3 and GPT4-Vision feedback loop. Show HN: A Dalle-3 and GPT4-Vision feedback loop",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=38432486"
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
        "text": "Prototype an alternative to A Dalle-3 and GPT4-Vision feedback loop. Use case: Show HN: A Dalle-3 and GPT4-Vision feedback loop"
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
      "example_id": "24ebbec6cfc5572746d53dd6",
      "content_sha256": "b4b620bbce9adc3a5c6071d2f4042ba80ea81a65fca95a19af4436bbafed2061",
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
        "source:hackernews"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "24ebbec6cfc5572746d53dd6",
          "evidence_id": "24ebbec6cfc5572746d53dd6#8f880033a2c6b04a",
          "platform": "hackernews",
          "quote": "Portable Secret – How I store my secrets and communicate privately. Show HN: Portable Secret – How I store my secrets and communicate privately",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=34083366"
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
        "text": "Prototype an alternative to Portable Secret – How I store my secrets and communicate privately. Use case: Show HN: Portable Secret – How I store my secrets and communicate privately"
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
      "example_id": "a9d615500e8565390759f5d6",
      "content_sha256": "15d92974c860afd7692885397cd1355c247e46c6258ec76a088cc9d9dfa95a0f",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "a9d615500e8565390759f5d6",
          "evidence_id": "a9d615500e8565390759f5d6#4a6fa6cf8caf2b57",
          "platform": "github",
          "quote": "rockbenben/ChatGPT-Shortcut. Stop writing prompts from scratch — a searchable prompt library for ChatGPT, Claude, Gemini and Cursor · Русский 한국어 العربية हिन्दी ไทย ｜ 别再从头写提示词：现成的拿来就用，好用的收进自己的库",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/rockbenben/ChatGPT-Shortcut"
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
        "text": "Prototype an alternative to rockbenben/ChatGPT-Shortcut. Use case: Stop writing prompts from scratch — a searchable prompt library for ChatGPT, Claude, Gemini and Cursor · Русский 한국어 العربية हिन्दी ไทย ｜ 别再从头写提示词：现成的拿来就用，好用的收进自己的库"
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
      "example_id": "3a757cb98077de3bcfbfce32",
      "content_sha256": "49a39ad8cfbfd0ae310f01ccae64a25f3f103c329efa4bcb45389f8ff7a74f63",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "3a757cb98077de3bcfbfce32",
          "evidence_id": "3a757cb98077de3bcfbfce32#030bb8ea8da5bce9",
          "platform": "github",
          "quote": "alexpfau/calendar-card-pro. 📅 A sleek and highly customizable calendar card for Home Assistant, designed for performance and a clean, modern look.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/alexpfau/calendar-card-pro"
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
        "text": "Prototype an alternative to alexpfau/calendar-card-pro. Use case: 📅 A sleek and highly customizable calendar card for Home Assistant, designed for performance and a clean, modern look."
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
      "example_id": "172d8fe8ce22e0b411a29be1",
      "content_sha256": "9b415261f916117e7b3bc2fdbfa7b0222049ff8936b8df40ecc0dc01a11fb70b",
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
          "card_id": "172d8fe8ce22e0b411a29be1",
          "evidence_id": "172d8fe8ce22e0b411a29be1#f50aff8a459dd5ab",
          "platform": "yc",
          "quote": "Vastrm. Mass customized active apparel. We are building a full turn key…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/vastrm"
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
        "text": "Prototype an alternative to Vastrm. Use case: Mass customized active apparel. We are building a full turn key…"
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
      "example_id": "a81986fb609eb1fd4d52415e",
      "content_sha256": "df7226ed7521f674ce1508b25f2838ebceffdc02ce5bc7e76b87f2fab53e4eb6",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "a81986fb609eb1fd4d52415e",
          "evidence_id": "a81986fb609eb1fd4d52415e#8affafbf2583f97a",
          "platform": "github",
          "quote": "fullcalendar/fullcalendar-react. The official React Component for FullCalendar",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/fullcalendar/fullcalendar-react"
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
        "text": "Prototype an alternative to fullcalendar/fullcalendar-react. Use case: The official React Component for FullCalendar"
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
      "example_id": "e28240c3aac5ce720f9311ab",
      "content_sha256": "bebf4929b1a57a601b5bd0c16935571098c1f8cfc537deff0294fed3ae0ad507",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "e28240c3aac5ce720f9311ab",
          "evidence_id": "e28240c3aac5ce720f9311ab#eb6c36a38b515df7",
          "platform": "github",
          "quote": "fullcalendar/fullcalendar-vue. The official Vue 3 component for FullCalendar",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/fullcalendar/fullcalendar-vue"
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
        "text": "Prototype an alternative to fullcalendar/fullcalendar-vue. Use case: The official Vue 3 component for FullCalendar"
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
      "example_id": "f58743ec300c2e48fee57080",
      "content_sha256": "fd93136e1f6097c67b9a07972d09dfad43e473ad98200c8db15d1fdbba5d85e4",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "f58743ec300c2e48fee57080",
          "evidence_id": "f58743ec300c2e48fee57080#e1885ca2c3ef9ade",
          "platform": "github",
          "quote": "srizzon/git-city. Your GitHub profile as a 3D pixel art building in an interactive city",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/srizzon/git-city"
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
        "text": "Prototype an alternative to srizzon/git-city. Use case: Your GitHub profile as a 3D pixel art building in an interactive city"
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
      "example_id": "bbab5e58e5c5ef97c78137fc",
      "content_sha256": "680179514e0cb34a0125949acdaf1c7b6b25b165de5e653be557776a1a7d8856",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "bbab5e58e5c5ef97c78137fc",
          "evidence_id": "bbab5e58e5c5ef97c78137fc#0146122366bbfdfa",
          "platform": "github",
          "quote": "Kanaries/Rath. Next generation of automated data exploratory analysis and visualization platform.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/Kanaries/Rath"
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
        "text": "Prototype an alternative to Kanaries/Rath. Use case: Next generation of automated data exploratory analysis and visualization platform."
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
      "example_id": "413318b5eb7f0bc257e5fb70",
      "content_sha256": "7598ce022ad43f71fc825853461256cebf7c998eb0de3402ed2f64bfc7aa598a",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "evidence:none",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0"
      ]
    }

### Input and source evidence

    {
      "evidence": [],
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
        "text": "Prototype an alternative to andremion/Music-Player. Use case: From UI Proposal to Code :notes::arrow_forward:"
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
      "example_id": "6008cb9c4c9b2d0edfede172",
      "content_sha256": "8580fc356a99cce84a8ac2a41a7adb1294ccfef3980f160d77b227555af1aa39",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "6008cb9c4c9b2d0edfede172",
          "evidence_id": "6008cb9c4c9b2d0edfede172#0da239a141101bc1",
          "platform": "github",
          "quote": "linagora/twake-legacy. Twake is a secure open source collaboration platform to improve organizational productivity.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/linagora/twake-legacy"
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
        "text": "Prototype an alternative to linagora/twake-legacy. Use case: Twake is a secure open source collaboration platform to improve organizational productivity."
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
      "example_id": "2cd4445bef6c42dbf9200f2b",
      "content_sha256": "5fa6ef3a5693aadb7d19c36a2e7bea044bbc752b47f42b9f442375a14764c2c0",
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
        "source:hackernews"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "2cd4445bef6c42dbf9200f2b",
          "evidence_id": "2cd4445bef6c42dbf9200f2b#d12c076f3f27c0d7",
          "platform": "hackernews",
          "quote": "hue.tools – open-source toolbox for colors. Show HN: hue.tools – open-source toolbox for colors",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=30362112"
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
        "text": "Prototype an alternative to hue.tools – open-source toolbox for colors. Use case: Show HN: hue.tools – open-source toolbox for colors"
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
      "example_id": "6ff83dd82e396272cbc4292f",
      "content_sha256": "23a47e005908aad61b71bf2a343d2eaf57b124fb125db7cb5de65c134c93f1b4",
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
          "card_id": "6ff83dd82e396272cbc4292f",
          "evidence_id": "6ff83dd82e396272cbc4292f#86b3d7f46d97a97d",
          "platform": "yc",
          "quote": "RoverRide. A universal urban transit app. Given all transportation options…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/roverride"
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
        "text": "Prototype an alternative to RoverRide. Use case: A universal urban transit app. Given all transportation options…"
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
      "example_id": "ee71043cc78d36476036f9f8",
      "content_sha256": "ef3acd93ae026ab8258421621f65119d87f4cc98e2039d60cce062f32d29d757",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "ee71043cc78d36476036f9f8",
          "evidence_id": "ee71043cc78d36476036f9f8#b7a053eb5f1104e4",
          "platform": "github",
          "quote": "nikolaydubina/go-recipes. 🦩 Tools for Go projects",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/nikolaydubina/go-recipes"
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
        "text": "Prototype an alternative to nikolaydubina/go-recipes. Use case: 🦩 Tools for Go projects"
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
      "example_id": "6c74db84157c9a375d4f0d0f",
      "content_sha256": "222d7b89977e582c01be7e25ff646dc2ab3ead6e1eb924d90b65c381d8146aef",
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
        "source:hackernews"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "6c74db84157c9a375d4f0d0f",
          "evidence_id": "6c74db84157c9a375d4f0d0f#a67854942967994a",
          "platform": "hackernews",
          "quote": "I made a web-based notepad with a built in unit calculator. Show HN: I made a web-based notepad with a built in unit calculator",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=32493946"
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
        "text": "Prototype an alternative to I made a web-based notepad with a built in unit calculator. Use case: Show HN: I made a web-based notepad with a built in unit calculator"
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
      "example_id": "22f270548bf5ffda63075064",
      "content_sha256": "082400f68bef75d51ab0d740dfb789c74c4cf8975f43751eaa199e2ece4ef9b9",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "22f270548bf5ffda63075064",
          "evidence_id": "22f270548bf5ffda63075064#3b5b2a21483c2151",
          "platform": "github",
          "quote": "jberkel/sms-backup-plus. Backup Android SMS, MMS and call log to Gmail / Gcal / IMAP",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/jberkel/sms-backup-plus"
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
        "text": "Prototype an alternative to jberkel/sms-backup-plus. Use case: Backup Android SMS, MMS and call log to Gmail / Gcal / IMAP"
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
      "example_id": "38ba689ea3b3ce047f666c26",
      "content_sha256": "6375ae510c8166b933f898c510e0bff897cf2509a35f4def724ec34aca136b08",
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
          "card_id": "38ba689ea3b3ce047f666c26",
          "evidence_id": "38ba689ea3b3ce047f666c26#1d3ac799d250a8a9",
          "platform": "yc",
          "quote": "Crohnology (by Healthy Labs). We turn Patients into Researchers.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/crohnology-by-healthy-labs"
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
        "text": "Prototype an alternative to Crohnology (by Healthy Labs). Use case: We turn Patients into Researchers."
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
      "example_id": "b63e41d425ef6e0459481524",
      "content_sha256": "8413916ea0bbaae815e977336a132771467002c0a4e1dc6a97f5e2a2f2768ad2",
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
          "card_id": "b63e41d425ef6e0459481524",
          "evidence_id": "b63e41d425ef6e0459481524#c14e5390df1d0c27",
          "platform": "yc",
          "quote": "Fond. Rewards and recognition SaaS for HR leaders",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/fond"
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
        "text": "Prototype an alternative to Fond. Use case: Rewards and recognition SaaS for HR leaders"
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
      "example_id": "01258c7c49c98faaf8a643b9",
      "content_sha256": "cfdc92de7b0599f0f7dbdee44d73f023a766fec2f83acf4cf195ebdaeb394613",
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
          "card_id": "01258c7c49c98faaf8a643b9",
          "evidence_id": "01258c7c49c98faaf8a643b9#2eb1f35e43e9046d",
          "platform": "yc",
          "quote": "Lever. Talent Acquisition Suite that combines ATS + Talent CRM",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/lever"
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
        "text": "Prototype an alternative to Lever. Use case: Talent Acquisition Suite that combines ATS + Talent CRM"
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
      "example_id": "c1b617714ba4b70c6ce7d33e",
      "content_sha256": "9f8944afbd882d9854c9ea0add058977e1ff2397b25197768c0cea4b45cee074",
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
        "source:hackernews"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "c1b617714ba4b70c6ce7d33e",
          "evidence_id": "c1b617714ba4b70c6ce7d33e#980d9d861f77b450",
          "platform": "hackernews",
          "quote": "Ultimate Plumber – a tool for writing Linux pipes with live preview. Show HN: Ultimate Plumber – a tool for writing Linux pipes with live preview",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=18291302"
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
        "text": "Prototype an alternative to Ultimate Plumber – a tool for writing Linux pipes with live preview. Use case: Show HN: Ultimate Plumber – a tool for writing Linux pipes with live preview"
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
      "example_id": "7ca36ab4b07dbd23036da31b",
      "content_sha256": "8221edd2aa8a8beab684fd8a6ec69c5491252383f09be149c40af3b1c6249b44",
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
        "source:hackernews"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "7ca36ab4b07dbd23036da31b",
          "evidence_id": "7ca36ab4b07dbd23036da31b#788d7c11c217b63d",
          "platform": "hackernews",
          "quote": "Fully-automatic image background removal tool. Show HN: Fully-automatic image background removal tool",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=18697601"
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
        "text": "Prototype an alternative to Fully-automatic image background removal tool. Use case: Show HN: Fully-automatic image background removal tool"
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
      "example_id": "b0ffc7e5868ee4ef333c1d6f",
      "content_sha256": "7e412c3e02d86d338130ca27c1bad69135ce07b0625bd303181523e2f7e2bb49",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "evidence:none",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0"
      ]
    }

### Input and source evidence

    {
      "evidence": [],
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
        "text": "Prototype an alternative to Omnisio. Use case: Edit and enhance online video. Acquired by Google in July 2008."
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
      "example_id": "a77936213f9125491e03fb53",
      "content_sha256": "81e8f8f560e02ecfa58f00e568178810114a933e35a5d877ab862090d91d3bd0",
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
          "card_id": "a77936213f9125491e03fb53",
          "evidence_id": "a77936213f9125491e03fb53#c091e19a272fe867",
          "platform": "yc",
          "quote": "Celery. Celery is a platform for pre-orders (www.trycelery.com). Accept…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/celery"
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
        "text": "Prototype an alternative to Celery. Use case: Celery is a platform for pre-orders (www.trycelery.com). Accept…"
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
      "example_id": "cdf583279fcaf4403aac5b7e",
      "content_sha256": "bab1bfdfaf826c2d0ed8cad9d1f22843e08066716d876f838daf14e9075d0fbd",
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
          "card_id": "cdf583279fcaf4403aac5b7e",
          "evidence_id": "cdf583279fcaf4403aac5b7e#440db2caeaea6c91",
          "platform": "yc",
          "quote": "DevCycle. Feature Flag Management Built for Developers",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/devcycle"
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
        "text": "Prototype an alternative to DevCycle. Use case: Feature Flag Management Built for Developers"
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
      "example_id": "f48e394c6896686c6cef2189",
      "content_sha256": "1e63a35b866b2eb921a7c4374060454d4c66ddf3202c2416f2503c292da1c0e6",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "evidence:none",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0"
      ]
    }

### Input and source evidence

    {
      "evidence": [],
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
        "text": "Prototype an alternative to Emoji to Scale. Use case: Show HN: Emoji to Scale"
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
      "example_id": "78571ae53b223aec91d4f882",
      "content_sha256": "7a6c0d571bc362ce6d7420b5e4dad8e7544170fb8b65c414d8e73d9fe2ac76cc",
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
        "source:hackernews"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "78571ae53b223aec91d4f882",
          "evidence_id": "78571ae53b223aec91d4f882#60a2d272c17dea31",
          "platform": "hackernews",
          "quote": "Arxiv Vanity – Read academic papers from Arxiv as responsive web pages. Show HN: Arxiv Vanity – Read academic papers from Arxiv as responsive web pages",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=15534580"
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
        "text": "Prototype an alternative to Arxiv Vanity – Read academic papers from Arxiv as responsive web pages. Use case: Show HN: Arxiv Vanity – Read academic papers from Arxiv as responsive web pages"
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
      "example_id": "8d3cae06e68669fd8766f7d3",
      "content_sha256": "ee77aeb7bc814dd410d31ee64f835db146938824dc99fe70bb4ec1356b08e794",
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
        "source:hackernews"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "8d3cae06e68669fd8766f7d3",
          "evidence_id": "8d3cae06e68669fd8766f7d3#ffad14af80c34666",
          "platform": "hackernews",
          "quote": "Retool – build internal tools faster. Show HN: Retool – build internal tools faster",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=17725966"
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
        "text": "Prototype an alternative to Retool – build internal tools faster. Use case: Show HN: Retool – build internal tools faster"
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
      "example_id": "07a551f9bb9fbe08de396b2a",
      "content_sha256": "bcefa0f0b37b439b4b76ba9ce2d2a63f0bcd4adb89aca906e0a1b3535d40e0ac",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "07a551f9bb9fbe08de396b2a",
          "evidence_id": "07a551f9bb9fbe08de396b2a#5ee12ceeca332659",
          "platform": "github",
          "quote": "guarinogabriel/Mac-CLI.  macOS command line tool for developers – The ultimate tool to manage your Mac. It provides a huge set of command line commands that automatize the usage of your Mac.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/guarinogabriel/Mac-CLI"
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
        "text": "Prototype an alternative to guarinogabriel/Mac-CLI. Use case:  macOS command line tool for developers – The ultimate tool to manage your Mac. It provides a huge set of command line commands that automatize the usage of your Mac."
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
      "example_id": "44c32e931461694d084a2a46",
      "content_sha256": "7f6e4261825a555434933049da55a8d145775564d935eafb000238c121cfa972",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "44c32e931461694d084a2a46",
          "evidence_id": "44c32e931461694d084a2a46#5cee4d7ff8315396",
          "platform": "github",
          "quote": "mark-when/markwhen. Make a cascading timeline from markdown-like text. Supports simple American/European date styles, ISO8601, images, links, locations, and more.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/mark-when/markwhen"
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
        "text": "Prototype an alternative to mark-when/markwhen. Use case: Make a cascading timeline from markdown-like text. Supports simple American/European date styles, ISO8601, images, links, locations, and more."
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
      "example_id": "22812573315be79766ee8a28",
      "content_sha256": "239ad468ad7027b9a85b5187ddae1dc0a54fb6f77cb05872432a3e7085285f34",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "22812573315be79766ee8a28",
          "evidence_id": "22812573315be79766ee8a28#1f012048f801577c",
          "platform": "github",
          "quote": "ondrajz/go-callvis. Visualize call graph of a Go program using Graphviz",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/ondrajz/go-callvis"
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
        "text": "Prototype an alternative to ondrajz/go-callvis. Use case: Visualize call graph of a Go program using Graphviz"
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
      "example_id": "81cbfaf9ccfd5e5e91e1cf63",
      "content_sha256": "1402d164fbea2a282aacb24f0d8f9b98b54bddc9d69d8197313950d25a5f144e",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "evidence:none",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0"
      ]
    }

### Input and source evidence

    {
      "evidence": [],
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
        "text": "Prototype an alternative to freeCodeCamp/freeCodeCamp. Use case: freeCodeCamp.org's open-source codebase and curriculum. Learn math, programming, and computer science for free."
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
      "example_id": "d136b31a2a91ec7e7eca11bf",
      "content_sha256": "a8e7c3728b20568dfb0ab869384fa983ce6a118482d4b7b3385cca36e331af37",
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
          "card_id": "d136b31a2a91ec7e7eca11bf",
          "evidence_id": "d136b31a2a91ec7e7eca11bf#afa039b8cac7b003",
          "platform": "yc",
          "quote": "Threadable. Mailing lists 2.0. Threadable makes group email less noisy and more…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/threadable"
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
        "text": "Prototype an alternative to Threadable. Use case: Mailing lists 2.0. Threadable makes group email less noisy and more…"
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
      "example_id": "611e63b5a4da4881636a4978",
      "content_sha256": "3042779e0ed10e0f521432de219666d8753895a45ea41c76024e5a79fb72b2dc",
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
        "source:hackernews"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "611e63b5a4da4881636a4978",
          "evidence_id": "611e63b5a4da4881636a4978#c8ff1c408f2776a8",
          "platform": "hackernews",
          "quote": "My SSH server knows who you are. Show HN: My SSH server knows who you are",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=10004678"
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
        "text": "Prototype an alternative to My SSH server knows who you are. Use case: Show HN: My SSH server knows who you are"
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
      "example_id": "1c77c391a735e5ee164ccc11",
      "content_sha256": "4aa051eb2e8f41f76802923c64ebe6f2d7a54522595d783ae5b524458dd18bc9",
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
          "card_id": "1c77c391a735e5ee164ccc11",
          "evidence_id": "1c77c391a735e5ee164ccc11#bde63186b3ba3001",
          "platform": "yc",
          "quote": "Convore. Hosted IRC and so much more.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/convore"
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
        "text": "Prototype an alternative to Convore. Use case: Hosted IRC and so much more."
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
      "example_id": "2e829aa901936c801c57a49b",
      "content_sha256": "63775b72c4cdd3c7555ee4c3ec9a88736b3a85c6780a0826ca200b0ed3951c92",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "2e829aa901936c801c57a49b",
          "evidence_id": "2e829aa901936c801c57a49b#e737df68c6280c68",
          "platform": "github",
          "quote": "TheThirdOne/rars. RARS -- RISC-V Assembler and Runtime Simulator",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/TheThirdOne/rars"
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
        "text": "Prototype an alternative to TheThirdOne/rars. Use case: RARS -- RISC-V Assembler and Runtime Simulator"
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
      "example_id": "5f9ed772f301e326c782f16e",
      "content_sha256": "3c58e753b08480d813b18879891e1bbb735c8ead7f4b126f151f9d64d5165b23",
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
          "card_id": "5f9ed772f301e326c782f16e",
          "evidence_id": "5f9ed772f301e326c782f16e#0275d83f62eb8872",
          "platform": "yc",
          "quote": "Clever. The platform that powers technology in the classroom.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/clever"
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
        "text": "Prototype an alternative to Clever. Use case: The platform that powers technology in the classroom."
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
      "example_id": "e47756c2f2dc69033197e483",
      "content_sha256": "6d122b33185fd357ef0b8a2e8386935db33fc0b1d315a5910d2749ff77e1af32",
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
        "source:hackernews"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "e47756c2f2dc69033197e483",
          "evidence_id": "e47756c2f2dc69033197e483#32dcb498fa55bcbb",
          "platform": "hackernews",
          "quote": "Little Rat – Chrome extension monitors network calls of all extensions. Show HN: Little Rat – Chrome extension monitors network calls of all extensions",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=37119942"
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
        "text": "Prototype an alternative to Little Rat – Chrome extension monitors network calls of all extensions. Use case: Show HN: Little Rat – Chrome extension monitors network calls of all extensions"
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
      "example_id": "b1f5ba89be31a3e3c96814d5",
      "content_sha256": "20c54b42aff13470e7f068642b38de1433676fbad8159d03e383d687cc5f2429",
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
          "card_id": "b1f5ba89be31a3e3c96814d5",
          "evidence_id": "b1f5ba89be31a3e3c96814d5#0574c5a554759e83",
          "platform": "yc",
          "quote": "Wit.ai. Natural Language for Developers --Wit is an API that makes it easy…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/wit-ai"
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
        "text": "Prototype an alternative to Wit.ai. Use case: Natural Language for Developers --Wit is an API that makes it easy…"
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
      "example_id": "57752b12abb0fd995b92aaec",
      "content_sha256": "a4ce4d489121e8e18e8b3437a9a49dd5ba18ac688fe57f22365e81e67a6871a5",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "evidence:none",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0"
      ]
    }

### Input and source evidence

    {
      "evidence": [],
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
        "text": "Prototype an alternative to Ninite. Use case: Simple third-party app patching and deployment for Windows."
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
      "example_id": "f9a464d20eb25466991e3cb3",
      "content_sha256": "460044162242cb207007ed215164de58d9992833cd35f1c4d87174e66cdaac73",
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
          "card_id": "f9a464d20eb25466991e3cb3",
          "evidence_id": "f9a464d20eb25466991e3cb3#a6dcf2ff80c46a5d",
          "platform": "yc",
          "quote": "Swapbox. Stop missing deliveries. Ship to Swapbox and pick up at our kiosks.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/swapbox"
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
        "text": "Prototype an alternative to Swapbox. Use case: Stop missing deliveries. Ship to Swapbox and pick up at our kiosks."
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
        "lexical_lead_count": 1
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on differentiation: lexical leads require human assessment; they do not establish a rubric score.",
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
      "example_id": "e901647157069c1a2462b748",
      "content_sha256": "5ce3dbcae5215bd0a02da140488f801125a44644911974ab8a33042e4d421a32",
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
        "source:hackernews"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "e901647157069c1a2462b748",
          "evidence_id": "e901647157069c1a2462b748#4175318f8e0af0cd",
          "platform": "hackernews",
          "quote": "YouTube Full Text Search – Search all of a channel from the commandline. Show HN: YouTube Full Text Search – Search all of a channel from the commandline",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=36009774"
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
        "text": "Prototype an alternative to YouTube Full Text Search – Search all of a channel from the commandline. Use case: Show HN: YouTube Full Text Search – Search all of a channel from the commandline"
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
      "example_id": "5bba2b6f2a9bd58e95894644",
      "content_sha256": "f1735cd43689105e3e1391433b1977ea0afc454b7c89b7e758a135572c4ea470",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "5bba2b6f2a9bd58e95894644",
          "evidence_id": "5bba2b6f2a9bd58e95894644#7f6669c77d5026ee",
          "platform": "github",
          "quote": "Flow-Launcher/Flow.Launcher. :mag: Quick file search & app launcher for Windows with community-made plugins",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/Flow-Launcher/Flow.Launcher"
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
        "text": "Prototype an alternative to Flow-Launcher/Flow.Launcher. Use case: :mag: Quick file search & app launcher for Windows with community-made plugins"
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
      "example_id": "594f287d30b187e2d8ce58f3",
      "content_sha256": "a1375baffda7bd6d5d7732ea0ea1110d227c4f6228fe896f489893e09816fea9",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "594f287d30b187e2d8ce58f3",
          "evidence_id": "594f287d30b187e2d8ce58f3#d926efcc59e33f31",
          "platform": "github",
          "quote": "geocompx/geocompr. Geocomputation with R: an open source book",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/geocompx/geocompr"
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
        "text": "Prototype an alternative to geocompx/geocompr. Use case: Geocomputation with R: an open source book"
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
      "example_id": "48901fea698a58903129e127",
      "content_sha256": "c61e780838fbce4116bff0bdf676c215b2818abed20d84529d076b128fd7c3f3",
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
          "card_id": "48901fea698a58903129e127",
          "evidence_id": "48901fea698a58903129e127#923928cfa7005aa5",
          "platform": "yc",
          "quote": "Cambly. On-demand access to English tutors over video chat.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/cambly"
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
        "text": "Prototype an alternative to Cambly. Use case: On-demand access to English tutors over video chat."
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
      "example_id": "6fccbdcb6d3e10823f07cf2c",
      "content_sha256": "8d0ca550b5c7eebadca21f420bb9775b2480a29d5f4dcedfc15cdf3734e55583",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "6fccbdcb6d3e10823f07cf2c",
          "evidence_id": "6fccbdcb6d3e10823f07cf2c#322b72ec5aa4cc22",
          "platform": "github",
          "quote": "AAChartModel/AAChartKit. 📈📊🚀🚀🚀An elegant modern declarative data visualization chart framework for iOS, iPadOS and macOS. Extremely powerful, supports line, spline, area, areaspline, column, bar, pie, scatter, angular gauges, arearange, areasplinerange, columnrange, bubble, box plot, error bars, funnel, waterfall and polar chart types. 极其精美而又强大的现代化声明式数据可视化图表框架,支持柱状图、条形图、折线图、曲线图、折线填充图、曲线填充图、气泡图、扇形图、环形图、散点图、雷达图、混合图等各种类型的多达几十种的信息图图表,完全满足工作所需.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/AAChartModel/AAChartKit"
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
        "text": "Prototype an alternative to AAChartModel/AAChartKit. Use case: 📈📊🚀🚀🚀An elegant modern declarative data visualization chart framework for iOS, iPadOS and macOS. Extremely powerful, supports line, spline, area, areaspline, column, bar, pie, scatter, angular gauges, arearange, areasplinerange, columnrange, bubble, box plot, error bars, funnel, waterfall and polar chart types. 极其精美而又强大的现代化声明式数据可视化图表框架,支持柱状图、条形图、折线图、曲线图、折线填充图、曲线填充图、气泡图、扇形图、环形图、散点图、雷达图、混合图等各种类型的多达几十种的信息图图表,完全满足工作所需."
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
        "lexical_lead_count": 1
      },
      "model": "evidence-rubric-v1",
      "reason": "Abstained on demand_pain: lexical leads require human assessment; they do not establish a rubric score.",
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
      "example_id": "b85c938aebf243c06d67d685",
      "content_sha256": "f929e20de804cb5719087d572bb2907b0bc5d268068a791e88461027788d13b4",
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
        "source:hackernews"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "b85c938aebf243c06d67d685",
          "evidence_id": "b85c938aebf243c06d67d685#84480fec2b39606b",
          "platform": "hackernews",
          "quote": "Culture Queries – The best questions to ask during your job interview. Show HN: Culture Queries – The best questions to ask during your job interview",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=15908812"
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
        "text": "Prototype an alternative to Culture Queries – The best questions to ask during your job interview. Use case: Show HN: Culture Queries – The best questions to ask during your job interview"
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
      "example_id": "6afc9257b9c61eb1973b5718",
      "content_sha256": "a20efa336af44998ee647d89a810372f79ea47bb16f4e291a0d7b456dc7234ef",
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
          "card_id": "6afc9257b9c61eb1973b5718",
          "evidence_id": "6afc9257b9c61eb1973b5718#4a20d3f0935c2552",
          "platform": "yc",
          "quote": "Trainzen. Educational assessments made easy. Eliminating paper-based exams in…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/trainzen"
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
        "text": "Prototype an alternative to Trainzen. Use case: Educational assessments made easy. Eliminating paper-based exams in…"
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
      "example_id": "4aed2221af21511903ff810d",
      "content_sha256": "ebe66319721d085526458fb811ac0361304be7d6094dc75ffdb30a20e53b9347",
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
          "card_id": "4aed2221af21511903ff810d",
          "evidence_id": "4aed2221af21511903ff810d#7ba89a5d85d972bd",
          "platform": "yc",
          "quote": "Viacycle. viaCycle makes simple, inexpensive bicycle sharing systems that allow…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/viacycle"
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
        "text": "Prototype an alternative to Viacycle. Use case: viaCycle makes simple, inexpensive bicycle sharing systems that allow…"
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
      "example_id": "b6b8cbf555d29becf65e29c1",
      "content_sha256": "7f92e442865bcfd8acd9abc5c5442dc3fe178299e0f3f5dd132e303aa14391bd",
      "origin": "m9_rule_teacher",
      "rubric_version": "rubric-v1",
      "reviewed": false,
      "review_decision": null,
      "selection_tags": [
        "abstention:present",
        "evidence:none",
        "origin:m9_rule_teacher",
        "score:competition:0.0",
        "score:demand_pain:0.0",
        "score:differentiation:0.0",
        "score:feasibility:0.0",
        "score:learning:0.0",
        "score:risk:0.0"
      ]
    }

### Input and source evidence

    {
      "evidence": [],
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
        "text": "Prototype an alternative to A new search engine UX I've been working on in my free time. Use case: Show HN: A new search engine UX I've been working on in my free time"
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
      "example_id": "0354ed8fedc6194f62ece698",
      "content_sha256": "0b05f1a17704f0275b7a6f171dd7ba47be4d57b920d0827c97f70a1ed564c4a2",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "0354ed8fedc6194f62ece698",
          "evidence_id": "0354ed8fedc6194f62ece698#38e0266495dd8c7a",
          "platform": "github",
          "quote": "brycewang-stanford/Auto-Empirical-Research-Skills. 🔬 A curated collection of 23,000+ agent skills for reproducible empirical research across 8 social science disciplines. | 精选 23,000+ AI Agent 技能库，覆盖 8 大社会科学学科的可复现实证研究，支持用户上传 Skills。-- Maintained by CoPaper.AI from Stanford REAP, the team behind StatsPAI.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/brycewang-stanford/Auto-Empirical-Research-Skills"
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
        "text": "Prototype an alternative to brycewang-stanford/Auto-Empirical-Research-Skills. Use case: 🔬 A curated collection of 23,000+ agent skills for reproducible empirical research across 8 social science disciplines. | 精选 23,000+ AI Agent 技能库，覆盖 8 大社会科学学科的可复现实证研究，支持用户上传 Skills。-- Maintained by CoPaper.AI from Stanford REAP, the team behind StatsPAI."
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
      "example_id": "107599a44bd07fd2234f0c25",
      "content_sha256": "1525819848013bda01aedf7e0131abae4ec4bf7c275616691497a4617ae306c9",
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
          "card_id": "107599a44bd07fd2234f0c25",
          "evidence_id": "107599a44bd07fd2234f0c25#0c025fa2a773293a",
          "platform": "yc",
          "quote": "Heyzap. Heyzap (acquired by Fyber for $45m in 2016) is one of the largest…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/heyzap"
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
        "text": "Prototype an alternative to Heyzap. Use case: Heyzap (acquired by Fyber for $45m in 2016) is one of the largest…"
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
      "example_id": "1bee3ea1719026660f334946",
      "content_sha256": "8826335ba669c02815f4f87922e7e62d3e6feefe675741889d89afec2b5aa9af",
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
        "source:hackernews"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "1bee3ea1719026660f334946",
          "evidence_id": "1bee3ea1719026660f334946#a355e08b882d01f7",
          "platform": "hackernews",
          "quote": "After 2.5 years on my side project, it has hit £500/month revenue. Show HN: After 2.5 years on my side project, it has hit £500/month revenue",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=25372464"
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
        "text": "Prototype an alternative to After 2.5 years on my side project, it has hit £500/month revenue. Use case: Show HN: After 2.5 years on my side project, it has hit £500/month revenue"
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
      "example_id": "c536aeea4ac29d02798f35b3",
      "content_sha256": "f80c289ea0c81ecf7d4c41507b65889db0e64670a0e06ed23e6d0f046028a9cc",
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
        "source:hackernews"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "c536aeea4ac29d02798f35b3",
          "evidence_id": "c536aeea4ac29d02798f35b3#016c616b20336a47",
          "platform": "hackernews",
          "quote": "A tool that transforms your whole list with just one example. Show HN: A tool that transforms your whole list with just one example",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=9432949"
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
        "text": "Prototype an alternative to A tool that transforms your whole list with just one example. Use case: Show HN: A tool that transforms your whole list with just one example"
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
      "example_id": "3e8a59d1ca257118ae1db301",
      "content_sha256": "70cdd1bea0213f04962bac1c7f19939bc7bc5ad016433dce0c6b0051e06ee2dc",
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
        "source:github"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "3e8a59d1ca257118ae1db301",
          "evidence_id": "3e8a59d1ca257118ae1db301#8c31722e0975857d",
          "platform": "github",
          "quote": "rathena/rathena. rAthena is an open-source cross-platform MMORPG server.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/rathena/rathena"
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
        "text": "Prototype an alternative to rathena/rathena. Use case: rAthena is an open-source cross-platform MMORPG server."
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
      "example_id": "1cfa8b3b51d07ef625e3163f",
      "content_sha256": "0fdb8e9a33f4f7b1debce1e58b6b2e98b00f8835a8595151d54c574c7d747ae9",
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
        "source:hackernews"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "1cfa8b3b51d07ef625e3163f",
          "evidence_id": "1cfa8b3b51d07ef625e3163f#5c28dd2bfce7152c",
          "platform": "hackernews",
          "quote": "RoughNotation – create and animate hand-drawn annotations on a web page. Show HN: RoughNotation – create and animate hand-drawn annotations on a web page",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=23339244"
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
        "text": "Prototype an alternative to RoughNotation – create and animate hand-drawn annotations on a web page. Use case: Show HN: RoughNotation – create and animate hand-drawn annotations on a web page"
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
      "example_id": "69a43ef98b4da41452501b4d",
      "content_sha256": "5937363cec4928667b79f9cda667b3c2223aaa6304fb47bba9d6c0235144b315",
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
          "card_id": "69a43ef98b4da41452501b4d",
          "evidence_id": "69a43ef98b4da41452501b4d#04a128c94a112200",
          "platform": "yc",
          "quote": "LendUp. LendUp is a socially responsible company on a mission to redefine…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/lendup"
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
        "text": "Prototype an alternative to LendUp. Use case: LendUp is a socially responsible company on a mission to redefine…"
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
      "example_id": "98824820fb4b9e0970e5071e",
      "content_sha256": "5ff0f46e0eb16afb48462e07728721a36023e922de5e61317d24cfd4cdfbfcc4",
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
        "source:hackernews"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "98824820fb4b9e0970e5071e",
          "evidence_id": "98824820fb4b9e0970e5071e#508c1b36ec9fd2e7",
          "platform": "hackernews",
          "quote": "Write a private diary using good old email. Show HN: Write a private diary using good old email",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=22045053"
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
        "text": "Prototype an alternative to Write a private diary using good old email. Use case: Show HN: Write a private diary using good old email"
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
      "example_id": "145cdec30a9c35674632b33f",
      "content_sha256": "7cbd2dcf37312cb08bf00c42d4f764a3aeb3cdcdb06c88fc390ca6eff66a5e33",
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
        "source:hackernews"
      ]
    }

### Input and source evidence

    {
      "evidence": [
        {
          "card_id": "145cdec30a9c35674632b33f",
          "evidence_id": "145cdec30a9c35674632b33f#62167b0d0bd1118c",
          "platform": "hackernews",
          "quote": "A visual guide to the most popular CSS properties. Show HN: A visual guide to the most popular CSS properties",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=13031492"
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
        "text": "Prototype an alternative to A visual guide to the most popular CSS properties. Use case: Show HN: A visual guide to the most popular CSS properties"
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

