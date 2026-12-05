from pathlib import Path

import yaml

ROOT = Path(__file__).parents[2]
EXPECTED_IMAGES = {
    "m1-gateway",
    "m2-backend",
    "m3-orchestrator",
    "m4-scouts",
    "m5-tool-layer",
    "m6-knowledge-base",
    "m6i-ingestion",
    "m7-analyst",
    "m8-idea-gen",
    "m9-scorers",
    "m10-scorer",
    "m11-verdict",
    "m12-guardrails",
    "m13-agenticops",
}
EXPECTED_PORTS = {
    "m1-gateway": 8000,
    "m2-backend": 8001,
    "m3-orchestrator": 8002,
    "m4-scouts": 8003,
    "m5-tool-layer": 8004,
    "m6-knowledge-base": 8005,
    "m6i-ingestion": 8006,
    "m7-analyst": 8007,
    "m8-idea-gen": 8008,
    "m9-scorers": 8009,
    "m10-scorer": 8010,
    "m11-verdict": 8011,
    "m12-guardrails": 8012,
    "m13-agenticops": 8013,
}


def test_each_application_image_has_healthcheck_and_non_root_user() -> None:
    for service in EXPECTED_IMAGES:
        dockerfile = ROOT / "docker" / f"{service}.Dockerfile"
        text = dockerfile.read_text(encoding="utf-8")
        assert "AS builder" in text
        assert "COPY --from=builder /opt/venv /opt/venv" in text
        assert "USER appuser" in text
        assert "PYTHONPATH=/app:/app/services" in text
        assert "HEALTHCHECK" in text
        assert "/health" in text
        assert f"EXPOSE {EXPECTED_PORTS[service]}" in text


def test_compose_declares_all_images_and_runtime_frontend_config() -> None:
    compose = yaml.safe_load((ROOT / "docker-compose.yml").read_text(encoding="utf-8"))
    services = compose["services"]
    assert EXPECTED_IMAGES <= services.keys()
    assert {"postgres", "redis", "frontend"} <= services.keys()
    assert (
        services["frontend"]["environment"]["M1_API_BASE_URL"]
        == "http://localhost:8000"
    )
    assert services["postgres"]["healthcheck"]["test"]
    assert services["redis"]["healthcheck"]["test"]
