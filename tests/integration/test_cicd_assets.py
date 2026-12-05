from pathlib import Path

ROOT = Path(__file__).parents[2]


def test_jenkins_references_existing_fail_closed_scripts() -> None:
    jenkins = (ROOT / "Jenkinsfile").read_text(encoding="utf-8")
    for name in (
        "build_and_scan_images.sh",
        "push_images.sh",
        "deploy.sh",
        "rollback.sh",
        "smoke_test.sh",
        "nightly_eval.sh",
    ):
        assert (ROOT / "scripts" / "ci" / name).exists()
        assert name in jenkins


def test_workflow_has_required_delivery_jobs_and_no_embedded_credentials() -> None:
    workflow = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    for name in (
        "secret-scan",
        "lint",
        "typecheck",
        "unit-tests",
        "contract-tests",
        "docker-build-scan",
        "manifest-validation",
    ):
        assert name in workflow
    assert "ghp_" not in workflow
    assert "password:" not in workflow.lower()


def test_delivery_scripts_reject_mutable_image_tags_and_have_nightly_outputs() -> None:
    build = (ROOT / "scripts" / "ci" / "build_and_scan_images.sh").read_text(
        encoding="utf-8"
    )
    push = (ROOT / "scripts" / "ci" / "push_images.sh").read_text(encoding="utf-8")
    deploy = (ROOT / "scripts" / "ci" / "deploy.sh").read_text(encoding="utf-8")
    nightly = (ROOT / "scripts" / "ci" / "nightly_eval.sh").read_text(encoding="utf-8")
    assert "40-character commit SHA" in build
    assert "40-character commit SHA" in push
    assert "40-character commit SHA" in deploy
    assert "eval/results/nightly" in nightly
    assert "manifest.json" in nightly
