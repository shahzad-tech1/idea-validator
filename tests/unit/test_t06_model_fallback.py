from services.agentic.model_fallback import infer_with_fallback
from services.shared.schemas import DimensionScore


def score() -> list[DimensionScore]:
    return [
        DimensionScore(
            dimension="risk",
            score=2,
            confidence=0.7,
            evidence_ids=["e1"],
            reason="test",
            rubric_version="r1",
        )
    ]


def test_local_provider_is_preferred() -> None:
    result = infer_with_fallback(score, list)
    assert result.provider == "local"
    assert result.fallback_used is False


def test_unavailable_local_provider_uses_hosted_fallback() -> None:
    calls = 0

    def unavailable() -> list[DimensionScore]:
        nonlocal calls
        calls += 1
        raise RuntimeError("container unavailable")

    result = infer_with_fallback(unavailable, score)
    assert result.provider == "hosted"
    assert result.fallback_used is True
    assert calls == 2
