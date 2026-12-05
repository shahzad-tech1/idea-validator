"""Offline inspection of dimension pilot responses and optional reviewer decisions."""

from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

CHECKS = tuple(f"check_{i}" for i in range(1, 6))
STATUSES = {"supported", "contradicted", "unknown"}


def read_json(path):
    def reject(value):
        raise ValueError(f"non-JSON constant: {value}")

    return json.loads(path.read_text(encoding="utf-8-sig"), parse_constant=reject)


def inspect_case(entry, root):
    request_path = root / entry["request"]
    response_path = root / entry["response"]
    if not request_path.exists():
        return {
            "id": entry["id"],
            "dimension": entry["dimension"],
            "response": str(entry["response"]),
            "status": "orphan_response" if response_path.exists() else "not_requested",
            "issues": ["response without request"] if response_path.exists() else [],
            "checks": {},
            "review": "pending",
        }
    request = read_json(request_path)["payload"]
    source = json.loads(request["messages"][1]["content"])
    evidence = {e["evidence_id"]: e.get("quote", "") for e in source["evidence"]}
    item = {
        "id": entry["id"],
        "dimension": entry["dimension"],
        "response": str(entry["response"]),
        "status": "missing_response",
        "issues": [],
        "checks": {},
        "review": "pending",
    }
    if not response_path.exists():
        return item
    raw = response_path.read_bytes()
    item["response_sha256"] = hashlib.sha256(raw).hexdigest()
    item["status"] = "response_recorded"
    item["envelope_json_valid"] = False
    item["answer_json_valid"] = None
    try:
        envelope = read_json(response_path)
        item["envelope_json_valid"] = True
        choice = envelope["choices"][0]
        item["finish_reason"] = choice.get("finish_reason")
        answer = json.loads(
            choice["message"]["content"],
            parse_constant=lambda x: (_ for _ in ()).throw(ValueError(x)),
        )
        item["answer_json_valid"] = True
        if not isinstance(answer, dict):
            raise ValueError("answer must be an object")
    except (ValueError, KeyError, IndexError, TypeError) as exc:
        if item["envelope_json_valid"]:
            item["answer_json_valid"] = False
        item["issues"].append(f"JSON/envelope: {exc}")
        return item
    if item["finish_reason"] != "stop":
        item["issues"].append("response not completed normally")
    if answer.get("dimension") != entry["dimension"]:
        item["issues"].append("dimension mismatch")
    checks = answer.get("checks")
    legacy = checks is None and isinstance(answer.get("features"), dict)
    if legacy:
        checks = {key: {"status": value} for key, value in answer["features"].items()}
        item["issues"].append(
            "legacy dimension-level citations cannot establish check-level citation coverage"
        )
    if not isinstance(checks, dict):
        item["issues"].append("missing checks")
        return item
    if set(checks) != set(CHECKS):
        item["issues"].append("expected exactly five checks")
    for key in CHECKS:
        check = checks.get(key)
        if not isinstance(check, dict) or check.get("status") not in STATUSES:
            item["issues"].append(f"{key}: missing or invalid status")
            continue
        status = check["status"]
        ids = check.get(
            "evidence_ids",
            [check.get("evidence_id")] if check.get("evidence_id") else [],
        )
        if not isinstance(ids, list) or any(
            not isinstance(i, str) or not i for i in ids
        ):
            item["issues"].append(f"{key}: invalid citations")
            ids = []
        unknown_ids = [i for i in ids if i not in evidence]
        quote = check.get("quote")
        quote_result = None
        if quote is not None and (quote != "" or status != "unknown"):
            quote_result = bool(
                isinstance(quote, str)
                and quote
                and any(quote in evidence.get(i, "") for i in ids)
            )
            if status != "unknown" and not quote_result:
                item["issues"].append(
                    f"{key}: quote missing or not found in cited excerpt"
                )
        if not legacy and (
            (status != "unknown" and not ids) or (status == "unknown" and ids)
        ):
            item["issues"].append(f"{key}: citation/status mismatch")
        if unknown_ids:
            item["issues"].append(f"{key}: unknown citation IDs: {unknown_ids}")
        item["checks"][key] = {
            "status": status,
            "evidence_ids": ids,
            "unknown_ids": unknown_ids,
            "quote_matches_cited_excerpt": quote_result,
            "reason": check.get("reason", check.get("rationale")),
            "semantic_review": "pending",
        }
    if len(item["checks"]) == 5:
        statuses = [c["status"] for c in item["checks"].values()]
        assessed = sum(s != "unknown" for s in statuses)
        item["coverage"] = {
            "assessed": assessed,
            "total": 5,
            "supported": statuses.count("supported"),
            "contradicted": statuses.count("contradicted"),
            "unknown": statuses.count("unknown"),
            "provisional_outcome": "score_eligible" if assessed >= 3 else "abstain",
        }
    if entry.get("agent_findings"):
        findings = read_json(root / entry["agent_findings"])
        if findings.get("response_sha256") != item["response_sha256"]:
            raise ValueError(f"{entry['id']}: agent findings response hash mismatch")
        observations = findings.get("checks")
        if not isinstance(observations, dict) or set(observations) - set(
            item["checks"]
        ):
            raise ValueError("invalid agent findings checks")
        for key, observation in observations.items():
            if (
                not isinstance(observation, dict)
                or not isinstance(observation.get("finding"), str)
                or not observation["finding"].strip()
            ):
                raise ValueError(f"{key}: agent finding required")
            item["checks"][key]["agent_finding"] = observation
        item["agent_findings"] = {
            "kind": "provisional_agent_not_human_review",
            "checks": len(observations),
        }
    if entry.get("review"):
        review = read_json(root / entry["review"])
        if review.get("response_sha256") != item["response_sha256"]:
            raise ValueError(f"{entry['id']}: review response hash mismatch")
        if (
            not isinstance(review.get("reviewer"), str)
            or not review["reviewer"].strip()
        ):
            raise ValueError("reviewer required")
        decisions = review.get("checks", {})
        if not isinstance(decisions, dict) or set(decisions) - set(item["checks"]):
            raise ValueError("invalid review checks")
        for key, decision in decisions.items():
            if (
                not isinstance(decision, dict)
                or decision.get("status") not in STATUSES
                or not isinstance(decision.get("reason"), str)
                or not decision["reason"].strip()
            ):
                raise ValueError(f"{key}: review requires status and reason")
            check = item["checks"][key]
            check["semantic_review"] = "reviewed"
            check["reviewed_status"] = decision["status"]
            check["review_reason"] = decision["reason"]
            check["corrected"] = decision["status"] != check["status"]
        item["review"] = "complete" if len(decisions) == 5 else "partial"
        item["reviewer"] = review["reviewer"]
        if len(decisions) == 5:
            assessed = sum(v["status"] != "unknown" for v in decisions.values())
            item["reviewed_coverage"] = {
                "assessed": assessed,
                "total": 5,
                "supported": sum(
                    v["status"] == "supported" for v in decisions.values()
                ),
                "contradicted": sum(
                    v["status"] == "contradicted" for v in decisions.values()
                ),
                "unknown": sum(v["status"] == "unknown" for v in decisions.values()),
                "provisional_outcome": "score_eligible" if assessed >= 3 else "abstain",
            }
    return item


def inspect_manifest(path):
    manifest = read_json(path)
    entries = manifest["cases"]
    ids = [e["id"] for e in entries]
    if len(ids) != len(set(ids)):
        raise ValueError("duplicate case IDs")
    items = [inspect_case(e, path.parent) for e in entries]
    counts = Counter(item["status"] for item in items)
    checks = [c for item in items for c in item["checks"].values()]
    return {
        "cases": len(items),
        "responses": counts["response_recorded"],
        "missing_responses": counts["missing_response"],
        "not_requested": counts["not_requested"],
        "orphan_responses": counts["orphan_response"],
        "json": {
            "envelope_valid": sum(i.get("envelope_json_valid") is True for i in items),
            "answer_valid": sum(i.get("answer_json_valid") is True for i in items),
        },
        "checks": {
            "observed": len(checks),
            **{s: sum(c["status"] == s for c in checks) for s in sorted(STATUSES)},
            "agent_findings": sum("agent_finding" in c for c in checks),
            "reviewed": sum(c["semantic_review"] == "reviewed" for c in checks),
            "corrected": sum(c.get("corrected", False) for c in checks),
            "assessed_with_check_citations": sum(
                c["status"] != "unknown" and bool(c["evidence_ids"]) for c in checks
            ),
            "unknown_citations": sum(len(c["unknown_ids"]) for c in checks),
            "quotes_checked": sum(
                c["quote_matches_cited_excerpt"] is not None for c in checks
            ),
            "quotes_matching": sum(
                c["quote_matches_cited_excerpt"] is True for c in checks
            ),
        },
        "coverage": {
            "eligible": sum(
                i.get("coverage", {}).get("provisional_outcome") == "score_eligible"
                for i in items
            ),
            "abstentions": sum(
                i.get("coverage", {}).get("provisional_outcome") == "abstain"
                for i in items
            ),
            "unavailable": sum("coverage" not in i for i in items),
        },
        "items": items,
        "limitations": [
            "Mechanical citation and quote matching do not establish semantic support or source truth.",
            "Score eligibility is provisional coverage only, not an approved score or label.",
            "Missing responses and unreviewed checks are not failures or negative judgments.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = (
        json.dumps(
            inspect_manifest(args.manifest),
            indent=2,
            ensure_ascii=False,
            allow_nan=False,
        )
        + "\n"
    )
    if args.output:
        with args.output.open("x", encoding="utf-8") as stream:
            stream.write(result)
    else:
        print(result, end="")


if __name__ == "__main__":
    main()
