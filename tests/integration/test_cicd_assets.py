from pathlib import Path


ROOT = Path(__file__).parents[2]


def test_jenkins_references_existing_fail_closed_scripts() -> None:
    jenkins = (ROOT / "Jenkinsfile").read_text(encoding="utf-8")
    for name in ("build_and_scan_images.sh", "push_images.sh", "deploy.sh", "rollback.sh", "smoke_test.sh", "nightly_eval.sh"):
        assert (ROOT / "scripts" / "ci" / name).exists()
        assert name in jenkins


def test_workflow_has_required_delivery_jobs_and_no_embedded_credentials() -> None:
    workflow = (ROOT / ".github" / "workflows" / "ci.yml").read_text(encoding="utf-8")
    for name in ("secret-scan", "lint", "typecheck", "unit-tests", "contract-tests", "docker-build-scan", "manifest-validation"):
        assert name in workflow
    assert "ghp_" not in workflow
    assert "password:" not in workflow.lower()
