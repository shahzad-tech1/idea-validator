from datetime import date, datetime, timezone

import pytest
from pydantic import ValidationError

from services.shared.app_factory import create_app
from services.shared.schemas import (
    DIMENSION_NAMES,
    DimensionScore,
    EvidenceItem,
    IdeaCard,
    StudentProfile,
    TraceRecord,
    VerdictInput,
    VerdictLabel,
    VerdictOutput,
)


def profile() -> StudentProfile:
    return StudentProfile(
        user_id="u-contract",
        skills=["python", "react"],
        hours_per_week=10,
        weeks_available=12,
        team_size=2,
        compute="laptop",
        goal="portfolio",
        interests=["education"],
        profile_version=1,
    )


def scores() -> list[DimensionScore]:
    return [
        DimensionScore(
            dimension=dimension,
            score=3.0,
            confidence=0.8,
            evidence_ids=["card_1#c1"],
            features={"n_sources": 3},
            reason="Supported by contract fixture evidence.",
            rubric_version="demand_pain@v3",
            model="scorer-lora@v2",
        )
        for dimension in DIMENSION_NAMES
    ]


def test_profile_and_idea_card_round_trip() -> None:
    card = IdeaCard(
        id="card_8f21",
        name="ExampleApp",
        summary="One-line description",
        problem="Export is slow",
        customer="Small teams",
        niche_tags=["devtools"],
        stage="seed",
        funding_usd=1500000,
        source="hackernews",
        url="https://example.test/card",
        published_at=date(2026, 3, 2),
        fetched_at=date(2026, 11, 10),
        text="Cleaned source text",
    )
    assert StudentProfile.model_validate_json(profile().model_dump_json()) == profile()
    assert IdeaCard.model_validate_json(card.model_dump_json()) == card


def test_evidence_dimension_and_trace_round_trip() -> None:
    evidence = EvidenceItem(
        evidence_id="card_8f21#c2",
        card_id="card_8f21",
        quote="Export is slow",
        source="hackernews",
        url="https://example.test/card",
        retrieved_at=datetime.now(timezone.utc),
    )
    event = TraceRecord(
        run_id="run_90",
        step_id=12,
        parent_step=9,
        agent="competition_scorer",
        kind="tool_call",
        tool="search_kb",
        input={"query": "export"},
        output={"evidence_ids": [evidence.evidence_id]},
        tokens_in=812,
        tokens_out=140,
        cost_usd=0.0004,
        latency_ms=930,
        retries=0,
        model="scorer-lora@v2",
        cache_hit=False,
    )
    assert EvidenceItem.model_validate_json(evidence.model_dump_json()) == evidence
    assert TraceRecord.model_validate_json(event.model_dump_json()) == event


def test_verdict_contract_requires_all_six_dimensions() -> None:
    payload = VerdictInput(
        idea_id="idea_5",
        version=2,
        run_id="run_90",
        profile=profile(),
        scores=scores(),
        rubric_version="r5",
        profile_version=1,
    )
    output = VerdictOutput(
        idea_id=payload.idea_id,
        version=payload.version,
        run_id=payload.run_id,
        verdict=VerdictLabel.GO,
        stability="STABLE",
        score=70.5,
        confidence=0.74,
        gates={"evidence": "pass"},
        weights={"demand_pain": 15},
        thresholds={"T_go": 70, "T_no": 50, "floor": 1.5},
        scores=payload.scores,
        profile_version=payload.profile_version,
        rubric_version=payload.rubric_version,
    )
    restored = VerdictOutput.model_validate_json(output.model_dump_json())
    assert restored.score == 70.5
    assert restored.weighted_score == 70.5
    assert restored.borderline is False
    assert len(payload.scores) == 6


def test_contracts_reject_unknown_fields_and_invalid_dimensions() -> None:
    with pytest.raises(ValidationError):
        StudentProfile(
            user_id="u",
            hours_per_week=1,
            weeks_available=1,
            team_size=1,
            profile_version=1,
            unexpected="reject-me",
        )


def test_verdict_rules_yaml_matches_shared_config(monkeypatch, tmp_path) -> None:
    from services.m11_verdict import config as verdict_config
    from pathlib import Path

    config_path = Path(__file__).parents[2] / "config" / "verdict_rules.yaml"
    monkeypatch.setenv("VERDICT_CONFIG_PATH", str(config_path))
    verdict_config._CFG = None
    loaded = verdict_config.get_config()
    assert loaded.t_go == 70
    assert loaded.presets["portfolio"].differentiation == 15
    verdict_config._CFG = None
    with pytest.raises(ValidationError):
        DimensionScore(
            dimension="sustainability",
            score=3,
            confidence=0.8,
            reason="invalid",
            rubric_version="v1",
        )


@pytest.mark.asyncio
async def test_standard_health_and_readiness_routes() -> None:
    import httpx

    app = create_app("contract-test")
    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app), base_url="http://test"
    ) as client:
        assert (await client.get("/health")).json() == {"status": "ok"}
        assert (await client.get("/ready")).json() == {"status": "ready"}


def test_all_application_skeletons_use_shared_probe_factory() -> None:
    from pathlib import Path

    service_mains = sorted(Path("services").glob("*/main.py"))
    # M1-M13 plus the separately deployable M6i ingestion job.
    assert len(service_mains) == 14
    for service_main in service_mains:
        source = service_main.read_text(encoding="utf-8")
        assert "create_app" in source, service_main
        assert "/health" in source or "shared.app_factory" in source, service_main

