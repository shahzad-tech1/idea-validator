import hashlib
import json

import pytest

from fine_tuning.evidence_pilot_public.assessment_report import inspect_manifest


def write(path, obj):
    path.write_text(json.dumps(obj), encoding="utf-8")


def test_offline_report_and_review_corrections(tmp_path):
    request = {
        "payload": {
            "messages": [
                {},
                {
                    "content": json.dumps(
                        {"evidence": [{"evidence_id": "e1", "quote": "actual excerpt"}]}
                    )
                },
            ]
        }
    }
    write(tmp_path / "request.json", request)
    checks = {
        f"check_{i}": {"status": "unknown", "evidence_id": "", "quote": ""}
        for i in range(1, 6)
    }
    checks["check_1"] = {
        "status": "supported",
        "evidence_id": "e1",
        "quote": "actual",
        "rationale": "claim",
    }
    checks["check_2"] = {
        "status": "contradicted",
        "evidence_id": "bad",
        "quote": "invented",
    }
    checks["check_3"] = {"status": "supported", "evidence_id": "e1", "quote": "excerpt"}
    response = {
        "choices": [
            {
                "finish_reason": "stop",
                "message": {
                    "content": json.dumps({"dimension": "risk", "checks": checks})
                },
            }
        ]
    }
    write(tmp_path / "response.json", response)
    manifest = {
        "cases": [
            {
                "id": "one",
                "dimension": "risk",
                "request": "request.json",
                "response": "response.json",
                "review": "review.json",
            },
            {
                "id": "missing",
                "dimension": "risk",
                "request": "request.json",
                "response": "missing.json",
            },
        ]
    }
    write(tmp_path / "manifest.json", manifest)
    decisions = {
        k: {"status": v["status"], "reason": "reviewed evidence"}
        for k, v in checks.items()
    }
    decisions["check_3"]["status"] = "unknown"
    write(
        tmp_path / "review.json",
        {
            "reviewer": "reviewer",
            "response_sha256": hashlib.sha256(
                (tmp_path / "response.json").read_bytes()
            ).hexdigest(),
            "checks": decisions,
        },
    )
    report = inspect_manifest(tmp_path / "manifest.json")
    assert report["missing_responses"] == 1
    assert report["checks"]["corrected"] == 1
    assert report["checks"]["unknown_citations"] == 1
    assert report["checks"]["quotes_matching"] == 2
    assert report["coverage"] == {"eligible": 1, "abstentions": 0, "unavailable": 1}
    assert report["items"][0]["reviewed_coverage"]["provisional_outcome"] == "abstain"
    write(tmp_path / "response.json", {})
    # A malformed replacement is reported as such, never treated as a reviewed answer.
    assert (
        inspect_manifest(tmp_path / "manifest.json")["items"][0]["answer_json_valid"]
        is False
    )


def test_stale_review_rejected(tmp_path):
    write(
        tmp_path / "r.json",
        {"payload": {"messages": [{}, {"content": '{"evidence": []}'}]}},
    )
    checks = {
        f"check_{i}": {"status": "unknown", "evidence_ids": []} for i in range(1, 6)
    }
    write(
        tmp_path / "a.json",
        {
            "choices": [
                {
                    "finish_reason": "stop",
                    "message": {
                        "content": json.dumps({"dimension": "risk", "checks": checks})
                    },
                }
            ]
        },
    )
    write(
        tmp_path / "v.json", {"reviewer": "A", "response_sha256": "stale", "checks": {}}
    )
    write(
        tmp_path / "m.json",
        {
            "cases": [
                {
                    "id": "a",
                    "dimension": "risk",
                    "request": "r.json",
                    "response": "a.json",
                    "review": "v.json",
                }
            ]
        },
    )
    with pytest.raises(ValueError, match="hash mismatch"):
        inspect_manifest(tmp_path / "m.json")


def test_agent_findings_are_not_human_reviews_and_future_requests_are_counted(tmp_path):
    write(
        tmp_path / "r.json",
        {"payload": {"messages": [{}, {"content": '{"evidence": []}'}]}},
    )
    checks = {
        f"check_{i}": {"status": "unknown", "evidence_ids": []} for i in range(1, 6)
    }
    write(
        tmp_path / "a.json",
        {
            "choices": [
                {
                    "finish_reason": "stop",
                    "message": {
                        "content": json.dumps({"dimension": "risk", "checks": checks})
                    },
                }
            ]
        },
    )
    digest = hashlib.sha256((tmp_path / "a.json").read_bytes()).hexdigest()
    write(
        tmp_path / "agent.json",
        {
            "response_sha256": digest,
            "checks": {
                "check_1": {"finding": "Needs review", "candidate_status": "supported"}
            },
        },
    )
    write(
        tmp_path / "m.json",
        {
            "cases": [
                {
                    "id": "a",
                    "dimension": "risk",
                    "request": "r.json",
                    "response": "a.json",
                    "agent_findings": "agent.json",
                },
                {
                    "id": "b",
                    "dimension": "learning",
                    "request": "future.json",
                    "response": "future-response.json",
                },
            ]
        },
    )
    report = inspect_manifest(tmp_path / "m.json")
    assert report["not_requested"] == 1
    assert report["checks"]["agent_findings"] == 1
    assert report["checks"]["reviewed"] == report["checks"]["corrected"] == 0
    assert report["items"][0]["checks"]["check_1"]["status"] == "unknown"
    write(tmp_path / "agent.json", {"response_sha256": "stale", "checks": {}})
    with pytest.raises(ValueError, match="agent findings response hash mismatch"):
        inspect_manifest(tmp_path / "m.json")
