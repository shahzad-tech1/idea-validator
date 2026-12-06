"""The prepared registry must require a login and TLS, and keep secrets out of the repo."""

from __future__ import annotations

import os
import shutil
import subprocess
from pathlib import Path

import pytest
import yaml

ROOT = Path(__file__).resolve().parents[2]
COMPOSE = ROOT / "ops/registry/docker-compose.registry.yml"
SETUP = ROOT / "ops/registry/setup_registry_auth.sh"


def registry_service() -> dict:
    return yaml.safe_load(COMPOSE.read_text(encoding="utf-8"))["services"]["registry"]


def test_registry_requires_htpasswd_login_and_tls() -> None:
    env = registry_service()["environment"]
    assert env["REGISTRY_AUTH"] == "htpasswd"
    assert env["REGISTRY_AUTH_HTPASSWD_PATH"] == "/auth/htpasswd"
    assert env["REGISTRY_HTTP_TLS_CERTIFICATE"] == "/certs/registry.crt"
    assert env["REGISTRY_HTTP_TLS_KEY"] == "/certs/registry.key"


def test_registry_keeps_existing_data_and_mounts_secrets_read_only() -> None:
    document = yaml.safe_load(COMPOSE.read_text(encoding="utf-8"))
    volume = document["volumes"]["registry-data"]
    assert volume["external"] is True
    assert volume["name"].startswith("${REGISTRY_DATA_VOLUME:?")
    binds = [
        entry for entry in registry_service()["volumes"] if "REGISTRY_AUTH_DIR" in entry
    ]
    assert len(binds) == 3
    assert all(entry.endswith(":ro") and ":?" in entry for entry in binds)


def test_registry_binds_loopback_by_default_and_runs_read_only() -> None:
    service = registry_service()
    assert service["ports"] == ["${REGISTRY_BIND_ADDRESS:-127.0.0.1}:5000:5000"]
    assert service["read_only"] is True
    assert "no-new-privileges:true" in service["security_opt"]


def test_registry_files_contain_no_credentials() -> None:
    for path in (COMPOSE, SETUP):
        text = path.read_text(encoding="utf-8")
        assert "BEGIN" not in text  # no embedded certificate or key
        assert "$2y$" not in text and "$2b$" not in text  # no bcrypt hash


def run_setup(output: Path, *args: str) -> subprocess.CompletedProcess[str]:
    bash = shutil.which("bash")
    if not bash or not shutil.which("openssl"):
        pytest.skip("bash and openssl are required")
    env = {**os.environ, "REGISTRY_AUTH_DIR": output.as_posix()}
    return subprocess.run(
        [bash, SETUP.as_posix(), *args],
        env=env,
        capture_output=True,
        text=True,
        timeout=120,
        check=False,
    )


def test_setup_creates_verifiable_certificates_and_refuses_overwrite(
    tmp_path: Path,
) -> None:
    output = tmp_path / "registry-auth"
    first = run_setup(output, "--certs-only")
    assert first.returncode == 0, first.stderr
    assert {path.name for path in output.iterdir()} == {
        "ca.crt",
        "ca.key",
        "registry.crt",
        "registry.key",
    }
    assert "BEGIN CERTIFICATE" in (output / "registry.crt").read_text(encoding="utf-8")
    second = run_setup(output, "--certs-only")
    assert second.returncode != 0
    assert "already exists" in second.stderr


def test_setup_refuses_output_inside_repository() -> None:
    target = ROOT / "ops/registry/should-not-exist"
    result = run_setup(target, "--certs-only")
    assert result.returncode != 0
    assert "inside the repository" in result.stderr
    assert not target.exists()
