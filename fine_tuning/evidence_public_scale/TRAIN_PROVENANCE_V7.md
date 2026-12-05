# Train evidence inventory for replacement v7

This offline inventory concerns `fine_tuning/data/t06-public-hn-replacement-v7`.
It makes the remaining previously identified YC source gaps actionable without
changing examples, labels, or review records. The machine-readable
[inventory](train-provenance-v7.json) binds each gap to the train example,
content hash, evidence ID, URL, and prior assessment reason. It reads only the
training file and checks that file against its manifest. Its source counts are
categories, not assertions that individual excerpts are verified or relevant.

There are 300 train scorer rows and 428 evidence records across them: 99
original GitHub listings, 84 README excerpts, 100 original Hacker News listings,
44 HN comments, 88 YC directory passages, and 13 original YC listings. These
counts are records, not independent sources or labels. All 13 original YC
listing records have previously documented unresolved source corrections,
including the Chute restoration. The inventory checks their row hashes and URLs
against the earlier assessments; those assessments are agent work, not human
review. Other categories can also contain unverified or irrelevant material.
Archived text is a source claim and does not prove it is true or suitable for a
score. See the collection and YC archive READMEs for provenance limitations.

The separate [mechanical audit](audit-replacement-v7.json) reports no mechanical
issues. It reports 300 train scorer examples, 60 curated train claim examples,
zero recorded reviews across splits, and zero confidence for every scorer
dimension. Placeholder zero scores do not indicate poor ideas. It does not
establish semantic support or independence. The validation and test files in
v7 were compared byte-for-byte with `t06-scorer-300-evidence` and match; their
contents were not used to revise the training evidence in this inventory.
Lexical and URL checks cannot rule out semantic or cross-site overlap.

To regenerate the inventory, choose a new output path:

```powershell
python -m fine_tuning.evidence_public_scale.train_provenance_inventory --data-dir fine_tuning/data/t06-public-hn-replacement-v7 --output PATH_TO_NEW_INVENTORY.json
```

The appropriate next step is source-specific investigation and real human
review, with new evidence kept separate until its provenance, relevance and
split isolation have been checked. This inventory does not satisfy the hosted
draft, human review, training, or model-comparison requirements.
