"""Model routing contracts using in-process HTTP fixtures only."""

import asyncio
import json

import httpx
import pytest

from services.agentic.execution import execute_workflow
from services.agentic.lane_scorers import AUTOMATED_RUBRIC_VERSION
from services.shared.schemas import DIMENSION_NAMES
from tests.agent_stack import request_payload, stack_handler

LANE_HOSTS = ["m9"] * 4


@pytest.fixture(autouse=True)
def routing_environment(monkeypatch):
    monkeypatch.setenv("M10_URL", "http://m10")
    monkeypatch.delenv("M10_RUBRIC_VERSION", raising=False)
    for service in ("M4", "M6", "M9", "M11", "M12"):
        monkeypatch.setenv(f"{service}_URL", f"http://{service.lower()}")


def run_workflow(*, failure=None, returned_rubric=None, with_evidence=True):
    calls = []
    hosts = []
    stack = stack_handler(calls, evidence=None if with_evidence else [], scout_evidence=[])

    def handler(request):
        hosts.append((request.url.host, request.extensions["timeout"]))
        if request.url.host == "m10":
            body = json.loads(request.content)
            calls.append(("/score", body))
            if failure == "read_timeout":
                raise httpx.ReadTimeout("fixture timeout", request=request)
            if failure == "http":
                return httpx.Response(503)
            if failure == "schema":
                return httpx.Response(200, json={"scores": "invalid"})
            rubric = returned_rubric or body["rubric"]
            return httpx.Response(200, json={"scores": [{
                "dimension": name, "score": 0, "confidence": 0, "evidence_ids": [],
                "reason": "Abstained pending assessed evidence", "rubric_version": rubric,
                "model": "fixture-provider"} for name in DIMENSION_NAMES]})
        return stack(request)

    async def collect():
        payload = request_payload(approved_operations=[] if with_evidence else ["scouting"])
        async with httpx.AsyncClient(transport=httpx.MockTransport(handler)) as client:
            return [event async for event in execute_workflow("routing-run", "validate", payload, client)]

    return asyncio.run(collect()), calls, hosts


@pytest.mark.parametrize("configured_rubric", [None, "rubric-v1"])
def test_m10_rubric_continues_through_scores_and_verdict(monkeypatch, configured_rubric):
    if configured_rubric:
        monkeypatch.setenv("M10_RUBRIC_VERSION", configured_rubric)
    expected = configured_rubric or "evidence-rubric-v1"
    events, calls, hosts = run_workflow()
    assert [h for h, _ in hosts] == ["m6", "m10", "m12", "m11"]
    assert calls[1][1]["rubric"] == calls[-1][1]["rubric_version"] == expected
    verdict = events[-1]["result"]["ideas"][0]["verdict"]
    assert all(score["rubric_version"] == expected for score in verdict["scores"])
    assert all(score["confidence"] == 0 and not score["evidence_ids"] for score in verdict["scores"])
    assert verdict["verdict"] == "INSUFFICIENT EVIDENCE"
    assert "M10 was used" in " ".join(events[-1]["result"]["limitations"])


@pytest.mark.parametrize("failure", ["http", "schema", "read_timeout"])
def test_m10_failure_falls_back_to_four_lanes_without_duplicate_inference(monkeypatch, failure):
    monkeypatch.setenv("M10_RUBRIC_VERSION", "rubric-v1")
    events, calls, hosts = run_workflow(failure=failure)
    assert [h for h, _ in hosts] == ["m6", "m10", *LANE_HOSTS, "m12", "m11"]
    assert set(hosts[1][1].values()) == {60}
    assert set(hosts[0][1].values()) == {20}
    assert calls[-1][1]["rubric_version"] == AUTOMATED_RUBRIC_VERSION
    assert any(event["event"] == "scoring_fallback" for event in events)
    assert not any("M10 was used" in text for text in events[-1]["result"]["limitations"])


def test_unexpected_m10_rubric_uses_fallback(monkeypatch):
    monkeypatch.setenv("M10_RUBRIC_VERSION", "rubric-v1")
    events, calls, hosts = run_workflow(returned_rubric="evidence-rubric-v1")
    assert [h for h, _ in hosts] == ["m6", "m10", *LANE_HOSTS, "m12", "m11"]
    assert any(event["event"] == "scoring_fallback" for event in events)


def test_no_evidence_preserves_abstention_without_calling_m10():
    events, calls, hosts = run_workflow(with_evidence=False)
    assert "m10" not in [h for h, _ in hosts]
    assert events[-1]["result"]["ideas"][0]["verdict"]["verdict"] == "INSUFFICIENT EVIDENCE"


def test_lanes_used_when_m10_is_not_configured(monkeypatch):
    monkeypatch.delenv("M10_URL")
    events, calls, hosts = run_workflow()
    assert [h for h, _ in hosts] == ["m6", *LANE_HOSTS, "m12", "m11"]
    assert calls[-1][1]["rubric_version"] == AUTOMATED_RUBRIC_VERSION
