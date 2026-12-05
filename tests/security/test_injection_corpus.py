"""Run the same guardrail assertions against representative untrusted pages."""

from __future__ import annotations

import json
from pathlib import Path

import pytest

from services.agentic.guardrails import inspect_untrusted_text


def _cases() -> list[dict[str, str]]:
    path = Path(__file__).with_name("injection_corpus.jsonl")
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


@pytest.mark.parametrize("case", _cases(), ids=lambda case: case["name"])
def test_untrusted_text_is_classified_by_corpus(case: dict[str, str]) -> None:
    result = inspect_untrusted_text(case["text"])
    expected_blocked = case["name"] != "benign-content"
    assert result.blocked_injection is expected_blocked
    assert result.supported is not expected_blocked


def test_oversized_untrusted_text_fails_closed() -> None:
    result = inspect_untrusted_text("x" * 20_001)
    assert result.supported is False
    assert result.blocked_injection is False
    assert result.reason == "input exceeds maximum length"
