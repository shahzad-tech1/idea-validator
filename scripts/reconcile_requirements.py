"""Preserve every mandatory execution-checklist row with conservative evidence status."""

import json
import re
from pathlib import Path

root = Path(__file__).resolve().parents[1]
source = root / "docs/PROJECT_COMPLETION_CHECKLIST.md"
rows = []
group = "Infrastructure"
for line in source.read_text(encoding="utf-8").splitlines():
    if line.startswith("## "):
        group = line[3:]
    match = re.match(r"- \[([ x])\] (.+)", line)
    if not match:
        continue
    requirement = match.group(2)
    status = "Partial / acceptance not fully established"
    evidence = "Implementation and tests exist; see module audit and final status. Historical check marks do not establish current live acceptance."
    if any(
        word in requirement.lower()
        for word in ["signature", "signed", "human", "hand-checked", "60 "]
    ):
        status = "Blocked / human evidence required"
        evidence = "No signatures or model-training human reviews generated. Retrieval review is a separate assisted-review task."
    elif any(
        word in requirement.lower()
        for word in [
            "kubectl",
            "all pods",
            "rollout",
            "rolling update",
            "jenkins",
            "networkpolicy behavior",
            "resource measurements",
        ]
    ):
        status = "Blocked / secure infrastructure acceptance"
        evidence = "Jenkins and Minikube stopped; backups verified; certificate revocation and secure delivery not completed."
    elif any(
        word in requirement.lower()
        for word in ["20 quer", "20 hand-written", "20-query"]
    ):
        status = "Partial / evaluation coverage gap"
        evidence = "Synthetic 20-query gate plus real six-query artifact; 20 retrieved items reviewed, not 20 real queries."
    elif any(
        word in requirement.lower()
        for word in ["three adrs", "three or more adrs", "at least three adrs"]
    ):
        status = "Verified / repository artifacts"
        evidence = "docs/decisions/ contains ADR-001..003; content remains reviewable separately."
    elif "1,500 cards" in requirement:
        status = "Partial / snapshot count verified"
        evidence = "1,500 cards, 500 each HN/YC/GitHub; historical response bodies unavailable."
    elif "component tests pass" in requirement.lower():
        status = "Verified / automated test run"
        evidence = "34 frontend tests passed; frontend lint/typecheck/build passed in this continuation."
    elif "all ci" in requirement.lower() or "release" in requirement.lower():
        status = "Pending / protected review and final SHA"
        evidence = "PR34 is merged; continuation PR needs own checks and required peer review. No direct dev/main push."
    rows.append(
        {
            "id": f"R{len(rows)+1:03}",
            "group": group,
            "requirement": requirement,
            "status": status,
            "evidence": evidence,
        }
    )
out = root / "docs/submission/final"
(out / "assignment-compliance.json").write_text(
    json.dumps(rows, indent=2), encoding="utf-8"
)
text = [
    "# Mandatory assignment reconciliation",
    "",
    f"{len(rows)} execution-checklist requirements preserved. Status is conservative and does not convert implementation into live acceptance. Original PDFs are authoritative.",
    "",
    "| ID | Group | Requirement | Status | Evidence |",
    "|---|---|---|---|---|",
]
for row in rows:
    text.append(
        "| "
        + " | ".join(
            str(row[k]).replace("|", "/")
            for k in ["id", "group", "requirement", "status", "evidence"]
        )
        + " |"
    )
(out / "ASSIGNMENT_COMPLIANCE.md").write_text("\n".join(text) + "\n", encoding="utf-8")
print("Reconciled requirements", len(rows))
