# T06 baseline audit

Baseline observed before the dataset changes, 2026-12-04. The checked-in draft
artifacts comprise 300 training rows (60 curated claim cases and 240 rule-teacher
scorer cases) and 30 rule-teacher validation rows. None is human reviewed.
There are 330 unique example IDs and 330 unique recorded content hashes across
these two files. This identity count alone is not a near-duplicate or leakage audit.

Across 270 scorer rows and six dimensions (1,620 scores), the score frequencies
are: 0.0: 216, 0.8: 7, 1.0: 1,368, 1.25: 2, 1.3: 22, 1.4: 2,
and 1.6: 3. Confidence frequencies are 0.0: 216 and 0.2: 1,404. These are
rule-generated drafts, not evidence of model performance or human agreement.

The original review gate counted reviewed training scorers but did not support
independent reviewed test references. The baseline comparison measured exact
JSON agreement against rule-generated answers. M10's model endpoint still
returns 501. Source snapshots have checksums, but original response bodies were
not retained and cannot independently establish historical source contents.
The rubric identifies dimensions but does not define complete score anchors or
confidence calibration; proposed draft rules must not be presented as validated.
