"""Check that a fresh checkout contains the required release artifacts."""
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def main() -> None:
    required = [
        "README.md",
        "docs/submission/PROJECT_REPORT.pdf",
        "docs/submission/PROJECT_REPORT.md",
        "docs/reports/README.md",
        "docs/AI_USAGE_LOG.md",
        "docs/CONTRIBUTIONS.md",
        "docs/decisions/ADR-001-deterministic-verdict-engine.md",
        "docs/decisions/ADR-002-service-decomposition-and-egress-isolation.md",
        "docs/decisions/ADR-003-scoring-model-and-fallback-strategy.md",
    ]
    missing = [path for path in required if not (ROOT / path).is_file()]
    if missing:
        raise SystemExit(f"missing release artifacts: {missing}")
    forbidden_suffixes = {".safetensors", ".pt", ".pth", ".bin"}
    forbidden = [
        path.relative_to(ROOT)
        for path in ROOT.rglob("*")
        if path.is_file() and path.suffix.lower() in forbidden_suffixes
    ]
    if forbidden:
        raise SystemExit(f"model weights must not be packaged: {forbidden}")
    print("release artifact audit passed: report, PDF, evidence index, logs, and ADRs present")


if __name__ == "__main__":
    main()
