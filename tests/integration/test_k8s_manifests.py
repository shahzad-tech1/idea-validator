from pathlib import Path

import yaml

ROOT = Path(__file__).parents[2]
K8S = ROOT / "k8s"
WORKLOADS = {
    "frontend": 80,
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


def _objects() -> list[dict]:
    objects = []
    for path in K8S.glob("*.yaml"):
        objects.extend(
            item
            for item in yaml.safe_load_all(path.read_text(encoding="utf-8"))
            if item
        )
    return objects


def test_manifest_names_are_unique_and_namespaced() -> None:
    objects = _objects()
    keys = [
        (item["apiVersion"], item["kind"], item["metadata"]["name"]) for item in objects
    ]
    assert len(keys) == len(set(keys))
    for item in objects:
        if item["kind"] != "Namespace":
            assert item["metadata"].get("namespace") == "idea-validator"


def test_every_application_deployment_has_probes_resources_and_expected_port() -> None:
    deployments = {
        item["metadata"]["name"]: item
        for item in _objects()
        if item["kind"] == "Deployment"
    }
    assert set(WORKLOADS) <= set(deployments)
    for name, port in WORKLOADS.items():
        container = deployments[name]["spec"]["template"]["spec"]["containers"][0]
        assert container["ports"][0]["containerPort"] == port
        assert container["livenessProbe"]["httpGet"]["path"] == "/health"
        assert container["readinessProbe"]["httpGet"]["path"] == "/ready"
        assert set(container["resources"]) == {"requests", "limits"}
        assert {"cpu", "memory"} <= set(container["resources"]["requests"])
        assert {"cpu", "memory"} <= set(container["resources"]["limits"])


def test_config_network_policy_and_cronjob_invariants() -> None:
    objects = _objects()
    config = next(
        item
        for item in objects
        if item["kind"] == "ConfigMap"
        and item["metadata"]["name"] == "m11-verdict-rules"
    )
    rules = config["data"]["verdict_rules.yaml"]
    assert all(
        key in rules for key in ("t_go", "t_no", "floor", "demand_pain", "learning")
    )
    policies = {
        item["metadata"]["name"]: item
        for item in objects
        if item["kind"] == "NetworkPolicy"
    }
    assert "default-deny-ingress-egress" in policies
    assert "m5-tool-layer-external-egress" in policies
    assert (
        policies["m5-tool-layer-external-egress"]["spec"]["podSelector"]["matchLabels"][
            "app.kubernetes.io/name"
        ]
        == "m5-tool-layer"
    )
    cronjobs = [item for item in objects if item["kind"] == "CronJob"]
    assert {job["spec"]["concurrencyPolicy"] for job in cronjobs} == {"Forbid"}
    assert all(
        job["spec"]["jobTemplate"]["spec"]["backoffLimit"] <= 2 for job in cronjobs
    )
