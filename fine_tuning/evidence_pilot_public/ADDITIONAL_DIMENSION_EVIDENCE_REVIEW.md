# Additional train-side evidence review

This is an offline search for existing genuine evidence or explicit scoped plans
that could support at least three checks for additional dimensions. It is not a
human review or a numeric label. No training or inference was run; no existing
dataset or held-out file was changed. No new numeric examples were added.

## Search and provenance

The inspection covered the 300 scorer requests in each of the train files for
`t06-public-yc-context-corrected-v4`, `t06-public-hn-replacement-v7`, and
`t06-scorer-300-evidence`, and the 180 scorer requests in `data/train.jsonl`.
These versions overlap heavily, so these counts must not be summed as distinct
examples. The other rows are curated claim examples, not scorer requests. A
keyword scan of their scorer idea and evidence fields searched for estimates,
learning goals, portfolios, evaluation, and compute. Its only evaluation match
was a customer-feedback product, not a student's evaluation plan. Keyword
searches are not an exhaustive semantic review.

The existing `fine_tuning/dataset.py` explicitly says that profiles and
prototype briefs are constructed. The v4 train scorer requests contain only
three repeating profiles: all specify one student, eight hours a week and six
weeks, cycling through three pairs of skills. These are constructed inputs,
not evidence of a particular person's skills, time, objectives, or plans.
The source listings may be genuine historical claims, but do not turn the
constructed profiles into real student records. The archive assessment in
`SIX_DIMENSION_ASSESSMENT.md` and the provenance inventory in
`../evidence_public_scale/TRAIN_PROVENANCE_V7.md` were also inspected.

## Findings

* **Feasibility:** The AudioKit request contains third-party framework and
  platform information. It does not document the prospective team's actual
  hours, an estimated work breakdown, applicable skills or acquisition plan,
  available compute, dependency access for its use, or a bounded prototype
  under those constraints. No three checks can be assessed for the actual
  student from this material. In particular, a framework's existence is not
  a scoped estimate or a demonstration by this team.
* **Learning:** The AudioKit and heatmap materials describe existing projects
  by other authors. They do not establish a student's desired skills, their
  practice or credible project plan, a student artifact, permission to share it,
  or evaluation of their work. A listing about customer feedback is not
  feedback on the proposed project. No three checks can be assessed.
* **Differentiation:** The archived OpenAPI authentication comments identify
  a potential need, but the existing evidence does not establish a proposed
  feature's tested advantage over a relevant alternative or repeatable
  demonstration. No additional three-check example was established.
* **Risk:** Descriptions of software or network traffic are not scoped legal,
  privacy, safety, platform, or dependency reviews for a particular use. No
  additional three-check example was established; absence of a reported
  concern is not evidence that no concern exists.

These are findings about the inspected material, not a claim that no genuine
plan or relevant evidence exists elsewhere. Suitable next inputs would be an
authentic, attributable project-specific brief with task estimates and
resources, and the participant's learning goals, intended artifact, sharing
conditions, and evaluation plan. Plans would remain prospective, and would
need source and split-isolation review before inclusion. The two previously
prepared conditional demand and competition candidates remain subject to their
documented independent conservative review and were not modified here.
