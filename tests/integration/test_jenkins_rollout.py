"""Offline contract tests: kubectl is replaced by a deterministic fake."""

import os
import shutil
import subprocess
from pathlib import Path

import yaml

ROOT = Path(__file__).parents[2]
BASH = shutil.which("bash")
if os.name == "nt":
    BASH = r"C:\Program Files\Git\bin\bash.exe"

FAKE = r'''#!/usr/bin/env bash
printf '%s\n' "$*" >> "$CALLS"
case "$*" in
  *" get deployment/"*)
    if [[ "$*" == *"annotations"* ]]; then
      [[ "$*" == *"deployment/${NO_REVISION:-never}"* ]] || printf 7
    elif [[ "$*" == *"deployment/${UNCHANGED:-never}"* ]]; then
      name="${UNCHANGED}"
      printf 'registry/%s:%s' "$name" "$TAG"
    else
      printf old-image
    fi ;;
  *"rollout status deployment/${FAIL_STATUS:-never}"*) exit 42 ;;
  *"rollout undo deployment/${FAIL_UNDO:-never}"*) exit 33 ;;
esac
'''


def run_script(tmp_path, script="deploy.sh", args=(), **settings):
    fake = tmp_path / "kubectl"
    fake.write_text(FAKE, encoding="utf-8", newline="\n")
    fake.chmod(0o755)
    calls = tmp_path / "calls"
    tag = "a" * 40
    env = os.environ.copy()
    env.update(PATH=str(tmp_path) + os.pathsep + env["PATH"], CALLS=str(calls),
               IMAGE_REGISTRY="registry", KUBECONFIG="unused", TAG=tag, **settings)
    if script == "deploy.sh":
        args = (tag,)
    result = subprocess.run([BASH, str(ROOT / "scripts" / "ci" / script), *args],
                            env=env, text=True, capture_output=True, check=False)
    return result, calls.read_text().splitlines() if calls.exists() else []


def test_image_only_success_and_unchanged(tmp_path):
    result, calls = run_script(tmp_path, UNCHANGED="frontend")
    assert result.returncode == 0, result.stderr
    assert len([c for c in calls if "set image" in c]) == 14
    assert not any(" apply " in c or "rollout undo" in c for c in calls)
    assert not any("set image deployment/frontend" in c for c in calls)


def test_failure_rolls_back_only_changed_in_reverse_and_preserves_error(tmp_path):
    result, calls = run_script(tmp_path, UNCHANGED="frontend", FAIL_STATUS="m2-backend",
                               FAIL_UNDO="m2-backend")
    assert result.returncode == 42
    undo = [c for c in calls if "rollout undo" in c]
    assert undo == ["-n idea-validator rollout undo deployment/m2-backend --to-revision=7",
                    "-n idea-validator rollout undo deployment/m1-gateway --to-revision=7"]
    assert "Rollback failed" in result.stderr


def test_missing_revision_stops_and_rolls_back_prior_changes(tmp_path):
    result, calls = run_script(tmp_path, NO_REVISION="m1-gateway")
    assert result.returncode != 0
    assert not any("set image deployment/m1-gateway" in c for c in calls)
    assert any("rollout undo deployment/frontend --to-revision=7" in c for c in calls)


def test_rollback_rejects_invalid_inputs_without_calls(tmp_path):
    result, calls = run_script(tmp_path, "rollback.sh", ("frontend:7", "other:8"))
    assert result.returncode != 0
    assert calls == []


def test_wrong_namespace_fails_before_kubectl(tmp_path):
    result, calls = run_script(tmp_path, KUBE_NAMESPACE="other")
    assert result.returncode != 0
    assert calls == []


def test_role_matches_deployments_and_has_only_expected_rights():
    role = yaml.safe_load((ROOT / "ops/jenkins/jenkins-image-rollout-role.yaml").read_text())
    manifests = list(yaml.safe_load_all((ROOT / "k8s/10-deployments.yaml").read_text()))
    deployments = {item["metadata"]["name"] for item in manifests if item and item["kind"] == "Deployment"}
    rules = role["rules"]
    assert role["kind"] == "Role" and role["metadata"]["namespace"] == "idea-validator"
    assert len(rules) == 2
    deploy_script = (ROOT / "scripts/ci/deploy.sh").read_text()
    services = deploy_script.split("SERVICES=(", 1)[1].split(")", 1)[0].split()
    assert set(rules[0]["resourceNames"]) == deployments == set(services)
    assert set(rules[0]["verbs"]) == {"get", "list", "watch", "patch"}
    assert rules[0]["resources"] == ["deployments"]
    assert rules[1]["resources"] == ["replicasets"] and rules[1]["verbs"] == ["list"]
