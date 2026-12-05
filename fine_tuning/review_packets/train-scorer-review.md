# Human review packet: train

Drafts only. A packet is not a review or approval. Inspect each source and the exact excerpt, then evaluate every reason, citation, score and confidence.

Accept only a correct answer; reject an incorrect answer; correct in a new dataset copy and review the new content hash. See fine_tuning/HUMAN_REVIEW.md.

A zero-confidence, uncited score can represent abstention, not a low score. If anchors are absent or inadequate, do not invent them.

## Rubric supplied (D:/SCD_Project/rubrics/rubric-v1-proposed.md)

    rubric_version: rubric-v1
    
    This document contains the full proposed scoring policy for review and possible promotion to rubric-v1. It is a draft and does not constitute approval. The policy text below describes its existing experimental version; deployment as rubric-v1 requires the separate human approval described at the end.
    
    # Proposed rubric and scorer: draft, not approved
    
    This proposal follows the requested guide page 7 format and project description page 4 direction. It is not an approved rubric, training authorization, or business-decision policy. All examples are hypothetical inventions, not real sources, observations, or approvals. Higher is better in every dimension, including fewer or weaker competitors and less risk. These numerical rules are proposed rather than guide-prescribed or calibrated.
    
    Each dimension has five binary checks below. A check earns one point if supported; an explicitly contradicted check earns zero. With exactly 0, 1, 2, 3, 4 or 5 supported checks, the draft score is respectively 0, 1, 2, 3, 4 or 5. A missing or unknown check means abstain for the dimension. The sums are equal-weight heuristics; they are not a validated measure of business viability. Level descriptions are the five numbered checks, so each of the 0–5 thresholds has an explicit numerical anchor.
    
    | Dimension | Five checks, in order (identifier: proposed criterion) |
    |---|---|
    | demand_pain | 1 `target_reports_problem`: target group reports the problem; 2 `weekly_problem`: problem recurs at least weekly; 3 `two_users_report`: at least two target users independently report it; 4 `workaround_spend`: users spend time or money on a workaround; 5 `user_commitment`: at least one target user has made a measurable commitment to address it. |
    | competition | 1 `two_alternatives_assessed`: at least two plausible alternatives have been assessed; 2 `at_most_two_alternatives`: no more than two plausible alternatives serve the target use; 3 `no_complete_alternative`: none satisfies all essential target needs; 4 `no_exclusive_barrier`: none has an exclusive distribution or access barrier; 5 `users_dissatisfied`: target users report dissatisfaction with an alternative. |
    | differentiation | 1 `unmet_need`: a specific unmet need is identified; 2 `feature_addresses_need`: the proposed feature addresses it; 3 `user_values_benefit`: at least one target user values the benefit; 4 `better_than_alternative`: comparison shows the benefit exceeds a relevant alternative; 5 `repeatable_demonstration`: a repeatable demonstration supports the advantage. |
    | feasibility | 1 `fits_hours`: estimated work fits available student/team hours; 2 `skills_available`: required skills are available; 3 `compute_available`: required compute fits available resources; 4 `dependencies_accessible`: necessary data and integrations are accessible; 5 `prototype_within_constraints`: a representative technical prototype works within those constraints. |
    | risk | 1 `no_legal_concern`: no unresolved legal concern is identified for the scope; 2 `no_privacy_concern`: no unresolved privacy concern is identified; 3 `no_safety_concern`: no unresolved safety concern is identified; 4 `no_platform_concern`: no unresolved platform or terms concern is identified; 5 `dependencies_reviewed`: dependencies and mitigations have been reviewed for the actual scope. |
    | learning | 1 `one_desired_skill`: at least one desired skill is practiced; 2 `two_desired_skills`: at least two desired skills are practiced; 3 `artifact_produced`: a demonstrable artifact is produced; 4 `artifact_shareable`: the artifact can be shared on the student's CV or portfolio; 5 `evaluation_documented`: work includes documented evaluation or feedback. |
    
    ## Hypothetical worked examples for each level
    
    In each cell the listed numbered checks are hypothetically supported and every unlisted check is hypothetically contradicted by reviewed evidence. Thus each example's score equals the number of listed checks. The examples are compact scenarios defined by the checks in the table above; they are not source claims. Other combinations can yield the same score. Absence of evidence alone cannot contradict a check.
    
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
    
    Complete dimensions receive a fixed draft confidence of 0.20, not a calibrated probability or source-quality measurement, and the supported and assessed check counts. Evidence IDs are deduplicated and sorted. Missing checks cause dimension abstention; a partially populated lane is marked abstained. A supported level zero is different from abstention. Outputs carry `rubric-v1-proposed` and `human-assessed-draft-rubric-v1`; opt-in is permission to experiment, not approval.
    
    Production M9 calls `services/workflow_providers.py::score_evidence` and remains unchanged. Integrating this draft needs an explicitly versioned request for observations and opt-in, provenance and guardrail review, and continued decision abstention for draft results. Do not use these scores as training labels or validated verdict inputs. No approval is recorded here.
    
    
    ## demand_pain
    
    | demand_pain | 1 `target_reports_problem`: target group reports the problem; 2 `weekly_problem`: problem recurs at least weekly; 3 `two_users_report`: at least two target users independently report it; 4 `workaround_spend`: users spend time or money on a workaround; 5 `user_commitment`: at least one target user has made a measurable commitment to address it. |
    
    ## competition
    
    | competition | 1 `two_alternatives_assessed`: at least two plausible alternatives have been assessed; 2 `at_most_two_alternatives`: no more than two plausible alternatives serve the target use; 3 `no_complete_alternative`: none satisfies all essential target needs; 4 `no_exclusive_barrier`: none has an exclusive distribution or access barrier; 5 `users_dissatisfied`: target users report dissatisfaction with an alternative. |
    
    ## differentiation
    
    | differentiation | 1 `unmet_need`: a specific unmet need is identified; 2 `feature_addresses_need`: the proposed feature addresses it; 3 `user_values_benefit`: at least one target user values the benefit; 4 `better_than_alternative`: comparison shows the benefit exceeds a relevant alternative; 5 `repeatable_demonstration`: a repeatable demonstration supports the advantage. |
    
    ## feasibility
    
    | feasibility | 1 `fits_hours`: estimated work fits available student/team hours; 2 `skills_available`: required skills are available; 3 `compute_available`: required compute fits available resources; 4 `dependencies_accessible`: necessary data and integrations are accessible; 5 `prototype_within_constraints`: a representative technical prototype works within those constraints. |
    
    ## risk
    
    | risk | 1 `no_legal_concern`: no unresolved legal concern is identified for the scope; 2 `no_privacy_concern`: no unresolved privacy concern is identified; 3 `no_safety_concern`: no unresolved safety concern is identified; 4 `no_platform_concern`: no unresolved platform or terms concern is identified; 5 `dependencies_reviewed`: dependencies and mitigations have been reviewed for the actual scope. |
    
    ## learning
    
    | learning | 1 `one_desired_skill`: at least one desired skill is practiced; 2 `two_desired_skills`: at least two desired skills are practiced; 3 `artifact_produced`: a demonstrable artifact is produced; 4 `artifact_shareable`: the artifact can be shared on the student's CV or portfolio; 5 `evaluation_documented`: work includes documented evaluation or feedback. |
    
    Training requires `--rubric` pointing to the policy and `--rubric-approval`
    pointing to a separate JSON record with `rubric_version` (`rubric-v1`),
    `rubric_sha256` (SHA-256 of the exact
    policy bytes), `reviewer_kind` (`human`), `reviewer`, `reviewed_on`
    (ISO date), `attestation_ref`, and `decision` (`approved`). The reviewer and
    attestation must be real and independently verifiable. The software checks
    the record and content binding. The policy must declare `rubric_version:
    rubric-v1` on its own line and contain one `##` section for each of the six
    dimension IDs above, each with five ordered, named checks in the format used
    in those sections. These structural checks cannot verify the person or the
    adequacy of the policy. No approval is supplied here.

## Example

    {
      "example_id": "e6ab602318dcb5e7ecac69b1",
      "content_sha256": "75679f7be0c5ca3690627052fff1a7ecdfcf9473c454fc446c976809a84d225b",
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
          "card_id": "e6ab602318dcb5e7ecac69b1",
          "evidence_id": "e6ab602318dcb5e7ecac69b1#d893a12aa5d26ec8",
          "platform": "github",
          "quote": "pa7/heatmap.js. 🔥 JavaScript Library for HTML5 canvas based heatmaps",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/pa7/heatmap.js"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "a93404eb4d8c1b2c265d22dd",
      "content_sha256": "b8cb5de223932832cd07e6e5e5f9543419b6780abb887df6201c8d23b0c5aaee",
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
          "card_id": "a93404eb4d8c1b2c265d22dd",
          "evidence_id": "a93404eb4d8c1b2c265d22dd#44fff423ab72c972",
          "platform": "hackernews",
          "quote": "OpenAPI DevTools – Chrome extension that generates an API spec. Show HN: OpenAPI DevTools – Chrome extension that generates an API spec",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=38012032"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "cda53ea43e7880b9cc0caf06",
      "content_sha256": "02b8a083df67161f21b0cdea6f66d8e2a1eb65320739671190de379b70a07b82",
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
          "card_id": "cda53ea43e7880b9cc0caf06",
          "evidence_id": "cda53ea43e7880b9cc0caf06#2b03fde19d33cfa2",
          "platform": "yc",
          "quote": "Wevorce. Changing divorce for good by making it a way less horrible experience…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/wevorce"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "0cae95b65afb6a41bcbc97da",
      "content_sha256": "be8311f53e4c69690c6d89d7aee590b9e417d74cdbeb88ce29094cb53bfa841b",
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
          "card_id": "0cae95b65afb6a41bcbc97da",
          "evidence_id": "0cae95b65afb6a41bcbc97da#175262d751ecf45c",
          "platform": "github",
          "quote": "AudioKit/AudioKit. Audio synthesis, processing, & analysis platform for iOS, macOS and tvOS",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/AudioKit/AudioKit"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "d62f8ce7d4e4128449f118f3",
      "content_sha256": "e630d5c2f70d897b921f257b966c017097457110a5b7c2d5fefc63b2a1b5c6a2",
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
          "card_id": "d62f8ce7d4e4128449f118f3",
          "evidence_id": "d62f8ce7d4e4128449f118f3#46ae965d7cd744eb",
          "platform": "hackernews",
          "quote": "JS library to make your website instant. Show HN: JS library to make your website instant",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=7201353"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "f91e9ff51b07c24a1a08c828",
      "content_sha256": "fe1fe29b13a120b52a098ef1e881a4f283c19c57f9020189d435e2d885c9fa9c",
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
          "card_id": "f91e9ff51b07c24a1a08c828",
          "evidence_id": "f91e9ff51b07c24a1a08c828#aea647fd46e572bc",
          "platform": "yc",
          "quote": "Profig. The phone system for businesses. Manage everything from your company…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/profig"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "c5e893d8f469ebd7e3bad8af",
      "content_sha256": "7e140cd88e3ed41a1a3e01c375b99a26e5539029ca154df8b2049d5042034097",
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
          "card_id": "c5e893d8f469ebd7e3bad8af",
          "evidence_id": "c5e893d8f469ebd7e3bad8af#65644749c03a6f82",
          "platform": "github",
          "quote": "DreambigOu/ELI5. ELI5 — A Claude Code skill that explains anything to anyone: kids, managers, engineers, parents. Adapts tone, vocabulary, and analogies to match the audience.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/DreambigOu/ELI5"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "9338b43780b8d68ef983a05e",
      "content_sha256": "a0c1bd14c72603abdc63ca3129384f7f124fedf9bed991f324df6e45e1d2711c",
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
          "card_id": "9338b43780b8d68ef983a05e",
          "evidence_id": "9338b43780b8d68ef983a05e#1f6ce0b260f52821",
          "platform": "hackernews",
          "quote": "Beepberry – a portable e-paper computer for hackers. Show HN: Beepberry – a portable e-paper computer for hackers",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=35976488"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "909a844133fc2ff934dc5311",
      "content_sha256": "3b71cf43a00685efad3fdaf8c0f9d14fbd3301e51719e9c681d5deba992058ec",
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
          "card_id": "909a844133fc2ff934dc5311",
          "evidence_id": "909a844133fc2ff934dc5311#1c174b8a28029976",
          "platform": "yc",
          "quote": "Noora Health. Training patients and their families with health skills",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/noora-health"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "e14871af81b18377872924d1",
      "content_sha256": "f6a0e38ecbb899ab86c55163e2430170869bf1e488d6f3de4e0fe109259f7e0e",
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
          "card_id": "e14871af81b18377872924d1",
          "evidence_id": "e14871af81b18377872924d1#2b9597e4b6e6c2cb",
          "platform": "github",
          "quote": "cwuom/NeriPlayer. A native Android audio player that combines multi-source streaming, local control, rich lyrics, and self-hosted sync. / ✨ 一个把多源在线播放、本地管理、歌词体验和自建同步做进原生 Android 的音频播放器 🎵",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/cwuom/NeriPlayer"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "66ad2941eac2911addaf6ecc",
      "content_sha256": "50d27cddaa003ab224a2629d1faec059654052f83b7bb0b1af9bb41d5d95de78",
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
          "card_id": "66ad2941eac2911addaf6ecc",
          "evidence_id": "66ad2941eac2911addaf6ecc#f3940f6756d5b756",
          "platform": "hackernews",
          "quote": "30 Hour Jobs – a job board for shorter work weeks. Show HN: 30 Hour Jobs – a job board for shorter work weeks",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=19910691"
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
        "text": "Prototype an alternative to 30 Hour Jobs – a job board for shorter work weeks. Use case: Show HN: 30 Hour Jobs – a job board for shorter work weeks"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "a79591b1e34e22251cf630df",
      "content_sha256": "f9dad0c962c85902b472bf8dff88f54d79a4e7a614fc65167bc4e2a2da57afd4",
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
          "card_id": "a79591b1e34e22251cf630df",
          "evidence_id": "a79591b1e34e22251cf630df#103c020e289c91ba",
          "platform": "yc",
          "quote": "Everyme. The #1 private social network",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/everyme"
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
        "text": "Prototype an alternative to Everyme. Use case: The #1 private social network"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "7c324e0b011540629f85a1af",
      "content_sha256": "76d471d03d0de1e66f0fcbd7a67fa84ecc2fd07f2734a37f8f9a633ee87c1976",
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
          "card_id": "7c324e0b011540629f85a1af",
          "evidence_id": "7c324e0b011540629f85a1af#5c2fd620236d86d4",
          "platform": "github",
          "quote": "ridafkih/keeper.sh. Calendar sync tool & universal calendar MCP server. Aggregate, sync and control calendars on Google, Outlook, Office 365, iCloud, CalDAV or ICS.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/ridafkih/keeper.sh"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "6ea9f98a778cb031436d5a94",
      "content_sha256": "e1684e066fa4f1422bf6baf58e7e1cefd1d15b7bfd3fa5ad48e2eb9057eff25e",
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
          "card_id": "6ea9f98a778cb031436d5a94",
          "evidence_id": "6ea9f98a778cb031436d5a94#95cbe68ebfe42b71",
          "platform": "hackernews",
          "quote": "Obsidian for Mobile – Plain-text knowledge base on the go. Show HN: Obsidian for Mobile – Plain-text knowledge base on the go",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=27807850"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "3f5e84d60920b4cf904adac1",
      "content_sha256": "d64bcd0505c834dfa82f86cc68af4f658fe36c866a584642a59b43d89af4f113",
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
          "card_id": "3f5e84d60920b4cf904adac1",
          "evidence_id": "3f5e84d60920b4cf904adac1#a5d60df0146d502e",
          "platform": "yc",
          "quote": "Mattermark. Big Data Meets Startup Investing The best tool for tracking and…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/mattermark"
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
        "text": "Prototype an alternative to Mattermark. Use case: Big Data Meets Startup Investing The best tool for tracking and…"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "bff23877975f3d2b2ee6880a",
      "content_sha256": "95835760dd5fd5d36c27be662067b169182e187c99ba771f28eb6af087dc22a7",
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
          "card_id": "bff23877975f3d2b2ee6880a",
          "evidence_id": "bff23877975f3d2b2ee6880a#630223b112bbdb1c",
          "platform": "github",
          "quote": "Splode/pomotroid. :tomato: Simple and visually-pleasing Pomodoro timer",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/Splode/pomotroid"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "8beaea2971c31e859484e258",
      "content_sha256": "e1f0a55f59689cdf8bd9dac7ade1bd9520944d65d7400e90b57f1740e4a8b07e",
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
          "card_id": "8beaea2971c31e859484e258",
          "evidence_id": "8beaea2971c31e859484e258#3e38f80c63dab4f3",
          "platform": "hackernews",
          "quote": "I built a simulator for personal finance. Show HN: I built a simulator for personal finance",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=31083093"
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
        "text": "Prototype an alternative to I built a simulator for personal finance. Use case: Show HN: I built a simulator for personal finance"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "6c154d07d02f0dffcb9c8422",
      "content_sha256": "a401c96c6aa121fa372f3b042d63a3b811d48d49316e1669211edf83435b33b3",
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
          "card_id": "6c154d07d02f0dffcb9c8422",
          "evidence_id": "6c154d07d02f0dffcb9c8422#f43f85c681427d63",
          "platform": "yc",
          "quote": "Heap. Captures user interactions with no code to generate analytics.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/heap"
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
        "text": "Prototype an alternative to Heap. Use case: Captures user interactions with no code to generate analytics."
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "44056a99b245a093c678c01c",
      "content_sha256": "4e5ad7e76e7fdef62cb44ce1e19a4f3cea86fcae4c5e7cde6aa37d796db741a2",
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
          "card_id": "44056a99b245a093c678c01c",
          "evidence_id": "44056a99b245a093c678c01c#effd7186d1e8e992",
          "platform": "github",
          "quote": "blackcandy-org/blackcandy. A self hosted music streaming server",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/blackcandy-org/blackcandy"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "97f9d81e1e758a7a448b47d8",
      "content_sha256": "5be3b5f2fce675b5d3ad8d975d877e1fe197b3328be4d96190394049af61cfac",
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
          "card_id": "97f9d81e1e758a7a448b47d8",
          "evidence_id": "97f9d81e1e758a7a448b47d8#9662c53d62588894",
          "platform": "hackernews",
          "quote": "Control your Bose headphones from your Mac's menubar. Show HN: Control your Bose headphones from your Mac's menubar",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=27034904"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "3f15b4107cc0db45aef29f7e",
      "content_sha256": "feae7858490128a2327a75877a4fc94a565f9e5eabe203703a12ea070c9d57b6",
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "fcdd476aaf4b03f170ccb414",
      "content_sha256": "2d7cfe10d1a2d1ddf658e66247831cd3a4f7760d8342bf805119a19919e6eb8e",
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
          "card_id": "fcdd476aaf4b03f170ccb414",
          "evidence_id": "fcdd476aaf4b03f170ccb414#a394393fe52dc9e1",
          "platform": "github",
          "quote": "neutraltone/awesome-stock-resources. :city_sunrise: A collection of links for free stock photography, video and Illustration websites",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/neutraltone/awesome-stock-resources"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "be6b0192de3979cabc2c5d83",
      "content_sha256": "68941a0fdd9bbd66a81e02dd2cd17262d96ed3be1bcf30ebc2b89c3e9a9ddfc7",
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
          "card_id": "be6b0192de3979cabc2c5d83",
          "evidence_id": "be6b0192de3979cabc2c5d83#232628c24dfa3b8f",
          "platform": "yc",
          "quote": "SoundFocus. We are giving you 20/20 hearing when listening to the devices you…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/soundfocus"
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
        "text": "Prototype an alternative to SoundFocus. Use case: We are giving you 20/20 hearing when listening to the devices you…"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "65a5e7db7f6d8025ba9489ad",
      "content_sha256": "5b4817874c65f25f214053721c3cc75dbb0d7946278e96a0b16661819df2fa91",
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
          "card_id": "65a5e7db7f6d8025ba9489ad",
          "evidence_id": "65a5e7db7f6d8025ba9489ad#bbf6f7dc5705f865",
          "platform": "hackernews",
          "quote": "Automatic weekly meal planner, also plans your leftovers. Show HN: Automatic weekly meal planner, also plans your leftovers",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=5640336"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "3feb4cde5930c66aa8896977",
      "content_sha256": "b594865f2724c2a48b50e46e68a8c0a6f79a1c97e881e02c04fd5a3169aa614c",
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
          "card_id": "3feb4cde5930c66aa8896977",
          "evidence_id": "3feb4cde5930c66aa8896977#82e8c87b7ef28bb5",
          "platform": "github",
          "quote": "vivizzz007/vivi-music. Vivi-Music is an expressive Material 3–based YouTube Music client for Android.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/vivizzz007/vivi-music"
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
        "text": "Prototype an alternative to vivizzz007/vivi-music. Use case: Vivi-Music is an expressive Material 3–based YouTube Music client for Android."
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "274e96d6bde56afc36d1bde3",
      "content_sha256": "2d5ffff1d455c0343bce6684f540f2888aaf5ef6d3f6d93516d8a04a28a2fb55",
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
          "card_id": "274e96d6bde56afc36d1bde3",
          "evidence_id": "274e96d6bde56afc36d1bde3#1ca6cd496d546af9",
          "platform": "hackernews",
          "quote": "git-bug – Distributed bug tracker embedded in git. Show HN: git-bug – Distributed bug tracker embedded in git",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=17782121"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "90895cb75e20d2ba9f1e9054",
      "content_sha256": "070319f835ec52bb48e7e28ef133f712cb1199e7cf822d88a2bdb50a80fbd676",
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
          "card_id": "90895cb75e20d2ba9f1e9054",
          "evidence_id": "90895cb75e20d2ba9f1e9054#016ff69bfa11fd0c",
          "platform": "yc",
          "quote": "Ark. Ark organizes the world's social information.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/ark"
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
        "text": "Prototype an alternative to Ark. Use case: Ark organizes the world's social information."
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "489a0706e240cc4df2c81c0e",
      "content_sha256": "f8bf666f33c1e57900b6018f7c735744bbeb88c37206ff0a4dd81f4f308103cb",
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
          "card_id": "489a0706e240cc4df2c81c0e",
          "evidence_id": "489a0706e240cc4df2c81c0e#d9513b91a497240c",
          "platform": "github",
          "quote": "jwilber/roughViz. Reusable JavaScript library for creating sketchy/hand-drawn styled charts in the browser.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/jwilber/roughViz"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "a30207583869936ed19120dc",
      "content_sha256": "c7fc236bed534d0666a2daf241d4656d3de9793dd92f968be88a1173d2230cc5",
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
          "card_id": "a30207583869936ed19120dc",
          "evidence_id": "a30207583869936ed19120dc#e7781dbd0177ed53",
          "platform": "hackernews",
          "quote": "A random startup generator. Show HN: A random startup generator",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=9427856"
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
        "text": "Prototype an alternative to A random startup generator. Use case: Show HN: A random startup generator"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "c88c0e68662db3fdb1144932",
      "content_sha256": "a516f2fad14da4c4c7052df76c6c762f8e5db96c8b0c9d376af58d06d09a396b",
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
          "card_id": "c88c0e68662db3fdb1144932",
          "evidence_id": "c88c0e68662db3fdb1144932#818371d61e4a0112",
          "platform": "yc",
          "quote": "URX. Mobile ads that users like. Acquired by Pinterest in May 2016.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/urx"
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
        "text": "Prototype an alternative to URX. Use case: Mobile ads that users like. Acquired by Pinterest in May 2016."
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "3342184b2a72b19914ca18f7",
      "content_sha256": "629540c1738e70a99d106ae62012e72a0dab3d7c0a60d3102d85aeadbb2f1b93",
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
          "card_id": "3342184b2a72b19914ca18f7",
          "evidence_id": "3342184b2a72b19914ca18f7#9a606025d03d5ffc",
          "platform": "github",
          "quote": "alamkanak/Android-Week-View. Android Week View is an android library to display calendars (week view or day view) within the app. It supports custom styling.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/alamkanak/Android-Week-View"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "0a2773efdf3f722f72da4c63",
      "content_sha256": "f964f1b6fcf8b8276a423851221dcf1b49f494747c7027d97fdc0082a07993cd",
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
          "card_id": "0a2773efdf3f722f72da4c63",
          "evidence_id": "0a2773efdf3f722f72da4c63#a75ee2bfb4a3c859",
          "platform": "hackernews",
          "quote": "ESQLate – Build minimum viable admin panels with just SQL. Show HN: ESQLate – Build minimum viable admin panels with just SQL",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=22073037"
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
        "text": "Prototype an alternative to ESQLate – Build minimum viable admin panels with just SQL. Use case: Show HN: ESQLate – Build minimum viable admin panels with just SQL"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "cc23e3f538d449a3e0c1d0b5",
      "content_sha256": "b78e29eafccf2c57344861eae8aba9539c2903ba1e98dc20e199736ec99c0f32",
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
          "card_id": "cc23e3f538d449a3e0c1d0b5",
          "evidence_id": "cc23e3f538d449a3e0c1d0b5#809f35a763c54294",
          "platform": "yc",
          "quote": "Shoobs. We help you find and book tickets to great entertainment events that…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/shoobs"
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
        "text": "Prototype an alternative to Shoobs. Use case: We help you find and book tickets to great entertainment events that…"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "d73f43ab136abdd6c6579070",
      "content_sha256": "66499384163ee1268af51a7c956ad279417f830f17595a1d45d80163b39c9cad",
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
          "card_id": "d73f43ab136abdd6c6579070",
          "evidence_id": "d73f43ab136abdd6c6579070#7f71aa9e77f06fd3",
          "platform": "github",
          "quote": "gcui-art/suno-api. Use API to call the music generation AI of suno.ai, and easily integrate it into agents like GPTs.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/gcui-art/suno-api"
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
        "text": "Prototype an alternative to gcui-art/suno-api. Use case: Use API to call the music generation AI of suno.ai, and easily integrate it into agents like GPTs."
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "44dfa80e0d407b25031d3286",
      "content_sha256": "e7fe48939e9b3c1325ff6b7be42345ef9892e4422bab4aefa4770171336a0c9f",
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
          "card_id": "44dfa80e0d407b25031d3286",
          "evidence_id": "44dfa80e0d407b25031d3286#f0d6e9a37337210d",
          "platform": "hackernews",
          "quote": "Boltstream – Self-hosted full end-to-end live video streaming platform. Show HN: Boltstream – Self-hosted full end-to-end live video streaming platform",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=25328622"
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
        "text": "Prototype an alternative to Boltstream – Self-hosted full end-to-end live video streaming platform. Use case: Show HN: Boltstream – Self-hosted full end-to-end live video streaming platform"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "4d8c80216b0474e3c1f6141a",
      "content_sha256": "a9b36b08b3b295e2fd452a5d3a202a8ead825692cc8d9fe50398e9c7cf80356f",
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
          "card_id": "4d8c80216b0474e3c1f6141a",
          "evidence_id": "4d8c80216b0474e3c1f6141a#4c800d19c386e009",
          "platform": "yc",
          "quote": "InfluxData. The platform for building and operating time series applications.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/influxdata"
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
        "text": "Prototype an alternative to InfluxData. Use case: The platform for building and operating time series applications."
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "6267bd5c1b2ac7f2d9e5ff1d",
      "content_sha256": "9ed85cefbfe6ea2c64b3dd33e7d73b6b0d0891548f9cfc0f48788ba417d79adb",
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
          "card_id": "6267bd5c1b2ac7f2d9e5ff1d",
          "evidence_id": "6267bd5c1b2ac7f2d9e5ff1d#521205b3733e8846",
          "platform": "github",
          "quote": "projectstorm/react-diagrams. a super simple, no-nonsense diagramming library written in react that just works",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/projectstorm/react-diagrams"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "ce4df85b5730588550d18d7e",
      "content_sha256": "eabff8cdbb7a43b32d7dd71cf3fb3af0eabfe658b841c236c13b4911970496e4",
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
          "card_id": "ce4df85b5730588550d18d7e",
          "evidence_id": "ce4df85b5730588550d18d7e#931e7b37da3cd873",
          "platform": "hackernews",
          "quote": "I spent two years working on an HTML5 game. I finally released it. Show HN: I spent two years working on an HTML5 game. I finally released it",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=4684696"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "a886e348c23ecdbe6b012c98",
      "content_sha256": "f9cd4f6e48c5c0b4a0f1a52bd69ba518327ff2acb2d3c9078dc31bbd1f3e0eb5",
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
          "card_id": "a886e348c23ecdbe6b012c98",
          "evidence_id": "a886e348c23ecdbe6b012c98#09cd866fe3f29ae5",
          "platform": "yc",
          "quote": "Zesty. Zesty serves delicious, healthy meals from the best local restaurants…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/zesty"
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
        "text": "Prototype an alternative to Zesty. Use case: Zesty serves delicious, healthy meals from the best local restaurants…"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "9025e170955faa80155e238b",
      "content_sha256": "3d132309b4b0a9852037920e1947a76d2420c4f40b9beda272dbde7f1d507d4f",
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
          "card_id": "9025e170955faa80155e238b",
          "evidence_id": "9025e170955faa80155e238b#296e1cdd1fbd7a5d",
          "platform": "github",
          "quote": "APIs-guru/graphql-voyager. 🛰️ Represent any GraphQL API as an interactive graph",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/APIs-guru/graphql-voyager"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "793efe522c3afbd393b4ce15",
      "content_sha256": "e93ebfc9beb596d749f281585a4c01601dfc94452b7c9bf7e15b8604930dc805",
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
          "card_id": "793efe522c3afbd393b4ce15",
          "evidence_id": "793efe522c3afbd393b4ce15#7a6102e2e1f16dc3",
          "platform": "hackernews",
          "quote": "I've been writing daily TILs for a year. Show HN: I've been writing daily TILs for a year",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=11068902"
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
        "text": "Prototype an alternative to I've been writing daily TILs for a year. Use case: Show HN: I've been writing daily TILs for a year"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "928c5a8868fec42218945f89",
      "content_sha256": "97e25c0b59b8772762d36af771857d43efb8bf10c30db233125970559e7fc564",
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
          "card_id": "928c5a8868fec42218945f89",
          "evidence_id": "928c5a8868fec42218945f89#755f5431eac8d710",
          "platform": "yc",
          "quote": "Medisas. Medisas builds workflow & collaboration software for hospitals.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/medisas"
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
        "text": "Prototype an alternative to Medisas. Use case: Medisas builds workflow & collaboration software for hospitals."
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "a4f8dfdaf44c77f7dfc2ba5e",
      "content_sha256": "5ea78c652c90a2c8f5c6b905ea1e36c23c27ab5c8a93178be7cc84174721681b",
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
          "card_id": "a4f8dfdaf44c77f7dfc2ba5e",
          "evidence_id": "a4f8dfdaf44c77f7dfc2ba5e#e927444afcac4205",
          "platform": "hackernews",
          "quote": "Restfox – Open source lightweight alternative to Postman. Show HN: Restfox – Open source lightweight alternative to Postman",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=33287137"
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
        "text": "Prototype an alternative to Restfox – Open source lightweight alternative to Postman. Use case: Show HN: Restfox – Open source lightweight alternative to Postman"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "8227aa43fbfcc25ce405df4c",
      "content_sha256": "7af47aa0860c26d483203f009595e58550f3f3594103d4b26c4e8ba95870b07c",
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
          "card_id": "8227aa43fbfcc25ce405df4c",
          "evidence_id": "8227aa43fbfcc25ce405df4c#339bc50234ac05e2",
          "platform": "github",
          "quote": "DozenTwelve/Papermorph. An AI skill that turns books into animated, narrated, interactive web experiences",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/DozenTwelve/Papermorph"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "c0cbdb1b1e36016d3c0fa140",
      "content_sha256": "9faf85fdf1ab80d732ddc3569efa6cf357cd3f8badb2856cdeb9c16f03155817",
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
          "card_id": "c0cbdb1b1e36016d3c0fa140",
          "evidence_id": "c0cbdb1b1e36016d3c0fa140#9a74bce8616b0248",
          "platform": "yc",
          "quote": "Verbling. Language learning through video chat.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/verbling"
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
        "text": "Prototype an alternative to Verbling. Use case: Language learning through video chat."
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "6751e41da8172a4a0477dd36",
      "content_sha256": "2b6333fc96bc4f94dcf85ccb1d32189012f2eef22eab6ff862609f75b0db678d",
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
          "card_id": "6751e41da8172a4a0477dd36",
          "evidence_id": "6751e41da8172a4a0477dd36#bb88e751903440fd",
          "platform": "hackernews",
          "quote": "Trade stocks from the command line with no commission. Show HN: Trade stocks from the command line with no commission",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=23209142"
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
        "text": "Prototype an alternative to Trade stocks from the command line with no commission. Use case: Show HN: Trade stocks from the command line with no commission"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "d176e23f421072292741939f",
      "content_sha256": "6c5493273db905b33d452204eeecd3104668de4c94d3a2bbc7a0b0b0a60c2985",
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
          "card_id": "d176e23f421072292741939f",
          "evidence_id": "d176e23f421072292741939f#e482edbc3080d779",
          "platform": "github",
          "quote": "jyguyomarch/awesome-productivity. A curated list of delightful productivity resources.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/jyguyomarch/awesome-productivity"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "d0ed190ddd53388f770828fc",
      "content_sha256": "f98855739d47b0ac2f0bc754a53c479fe357767fb1e402d27d077ce3a73471c7",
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
          "card_id": "d0ed190ddd53388f770828fc",
          "evidence_id": "d0ed190ddd53388f770828fc#b6be766bc540ee64",
          "platform": "yc",
          "quote": "Chargehound. Automate your chargeback dispute process. (Acquired by PayPal)",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/chargehound"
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
        "text": "Prototype an alternative to Chargehound. Use case: Automate your chargeback dispute process. (Acquired by PayPal)"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "cce906381bce9f3f30e6e9cc",
      "content_sha256": "4066dd245e19659364a68ee2ba94db54b739c85596cf2859d29af2480a05cc6d",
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
          "card_id": "cce906381bce9f3f30e6e9cc",
          "evidence_id": "cce906381bce9f3f30e6e9cc#66b2703b56db6048",
          "platform": "hackernews",
          "quote": "I built a CNC-machine from scratch, using 40x 3D-printed parts. Show HN: I built a CNC-machine from scratch, using 40x 3D-printed parts",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=29096954"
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
        "text": "Prototype an alternative to I built a CNC-machine from scratch, using 40x 3D-printed parts. Use case: Show HN: I built a CNC-machine from scratch, using 40x 3D-printed parts"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "0530a18bee8ce2fff3b9f4a5",
      "content_sha256": "6811d361781f58192f6c72c7794da2a2cc56ab9163cae839ff503e079fe23e39",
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
          "card_id": "0530a18bee8ce2fff3b9f4a5",
          "evidence_id": "0530a18bee8ce2fff3b9f4a5#55e4ee33cae2dab0",
          "platform": "github",
          "quote": "AhmadHassan-BTed/Jantt. Free, open-source Gantt charts and roadmaps with built-in AI. No code, no paywalls: plan timelines, Kanban, dependencies, and budgets offline or in free cloud rooms, import/export MS Project and P6, or embed in React, Vue, Svelte, Python, and MCP.",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/AhmadHassan-BTed/Jantt"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "80496910a034860a8eb1aa72",
      "content_sha256": "047003d78fa8b3957359f26d322ac5a04a9962a477f5a593c45859ff74a59fff",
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
          "card_id": "80496910a034860a8eb1aa72",
          "evidence_id": "80496910a034860a8eb1aa72#e2d1c6c2268334e6",
          "platform": "yc",
          "quote": "CrowdMed. CrowdMed harnesses the wisdom of crowds to solve difficult medical…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/crowdmed"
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
        "text": "Prototype an alternative to CrowdMed. Use case: CrowdMed harnesses the wisdom of crowds to solve difficult medical…"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "913740ed4380dc54059e15ed",
      "content_sha256": "a78f0d5f100599a423f6eedb7a1b497310e04cc10e23d1a3f79b41cebc10fee2",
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
          "card_id": "913740ed4380dc54059e15ed",
          "evidence_id": "913740ed4380dc54059e15ed#a5f4e8eda488e555",
          "platform": "hackernews",
          "quote": "Twitch Roulette – Find and chat with streamers who are streaming alone. Show HN: Twitch Roulette – Find and chat with streamers who are streaming alone",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=23114103"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "ee6bbbbf3398e23a370df1d7",
      "content_sha256": "3491f9e801b99fff41ece9d4bea5b7efa0b932cbfbd3fd34077327dca2b03507",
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
          "card_id": "ee6bbbbf3398e23a370df1d7",
          "evidence_id": "ee6bbbbf3398e23a370df1d7#a4662f3990304914",
          "platform": "github",
          "quote": "mergisi/awesome-openclaw-agents. 197 production-ready AI agent templates for OpenClaw. SOUL.md configs across 24 categories. Submit yours!",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/mergisi/awesome-openclaw-agents"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "3bb98253522de7bccdc16b4c",
      "content_sha256": "719a1cbe5f211f9d6c29be63d577ee801b8c417f60fef9a4f46bbadf60c1e162",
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
          "card_id": "3bb98253522de7bccdc16b4c",
          "evidence_id": "3bb98253522de7bccdc16b4c#bbe15fc10e5c8cb3",
          "platform": "yc",
          "quote": "Posterous. Dead simple blogs by email",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/posterous"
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
        "text": "Prototype an alternative to Posterous. Use case: Dead simple blogs by email"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "fd11804edd483b5737155786",
      "content_sha256": "079d9638b39c4e4d7f6b86aa428750fbfdafb8e28023325b5a260d695dd89bbd",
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
          "card_id": "fd11804edd483b5737155786",
          "evidence_id": "fd11804edd483b5737155786#dbcb351cbcf3c58c",
          "platform": "hackernews",
          "quote": "HN.Academy – Top online courses recommended by Hacker News users. Show HN: HN.Academy – Top online courses recommended by Hacker News users",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=18816418"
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
        "text": "Prototype an alternative to HN.Academy – Top online courses recommended by Hacker News users. Use case: Show HN: HN.Academy – Top online courses recommended by Hacker News users"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "efc6a4dc80c6f06242e8475f",
      "content_sha256": "1639cb2176c0aa194e836a6137935f2d55d9b77ebbf3a6613fe4eed947e73329",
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
          "card_id": "efc6a4dc80c6f06242e8475f",
          "evidence_id": "efc6a4dc80c6f06242e8475f#df8d5df4346372d0",
          "platform": "github",
          "quote": "EbTech/rust-algorithms. Common data structures and algorithms in Rust",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/EbTech/rust-algorithms"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "84b04827d382352eedfcdff2",
      "content_sha256": "ccc885c8e4d4af2503a33a5b8c36d5381325481a7c1471bea05163625f464392",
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
          "card_id": "84b04827d382352eedfcdff2",
          "evidence_id": "84b04827d382352eedfcdff2#102743081b376b16",
          "platform": "yc",
          "quote": "One Degree. One Degree is a nonprofit organization that makes it easy for…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/one-degree"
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
        "text": "Prototype an alternative to One Degree. Use case: One Degree is a nonprofit organization that makes it easy for…"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "a01b45085f3fba9a467dea9b",
      "content_sha256": "2400dbd59779bb532e6cca2883d0169f140ca4d860eda531b1680e3071066266",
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
          "card_id": "a01b45085f3fba9a467dea9b",
          "evidence_id": "a01b45085f3fba9a467dea9b#4704b0e723374a5a",
          "platform": "hackernews",
          "quote": "Divjoy – React Codebase and UI Generator. Show HN: Divjoy – React Codebase and UI Generator",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "hackernews",
          "url": "https://news.ycombinator.com/item?id=20688044"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "08ce16a1b769f1990b038acb",
      "content_sha256": "6e0ecfa0fe23e089051dbcb007b093d954f615e5dc4e964d7ede04bfaf9f338b",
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
          "card_id": "08ce16a1b769f1990b038acb",
          "evidence_id": "08ce16a1b769f1990b038acb#620deef6a92a031e",
          "platform": "github",
          "quote": "navidrome/navidrome. 🎧 Your Personal Streaming Service",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "github",
          "url": "https://github.com/navidrome/navidrome"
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

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

## Example

    {
      "example_id": "66fb76ff8611ff7f1ff52666",
      "content_sha256": "03e9d82e58386ae01336f3e5c10082024c133f7f61c0b69d8405d427d5605075",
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
          "card_id": "66fb76ff8611ff7f1ff52666",
          "evidence_id": "66fb76ff8611ff7f1ff52666#571c6083d561f649",
          "platform": "yc",
          "quote": "Talkray (TiKL). Instantly talk or text to one or a group of friends at once with the…",
          "retrieved_at": "2026-12-03T00:00:00Z",
          "source": "yc",
          "url": "https://www.ycombinator.com/companies/talkray-tikl"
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
        "text": "Prototype an alternative to Talkray (TiKL). Use case: Instantly talk or text to one or a group of friends at once with the…"
      },
      "rubric": "rubric-v1"
    }

### Proposed answer: scores, reasons and citations

    {
      "fallback_used": false,
      "scores": [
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
        },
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
        },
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
        },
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
        },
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
        },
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
      ]
    }

Decision: __________  Reviewer: __________  Date: __________

Reason / corrections / attestation reference: ____________________

