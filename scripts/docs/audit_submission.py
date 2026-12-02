"""Fail-closed audit for the T14 documentation artifacts."""
from pathlib import Path

import fitz


ROOT = Path(__file__).resolve().parents[2]
REPORT = ROOT / "docs" / "submission" / "PROJECT_REPORT.md"
PDF = ROOT / "docs" / "submission" / "PROJECT_REPORT.pdf"
INDEX = ROOT / "docs" / "reports" / "README.md"


def main() -> None:
    required_sections = [
        "1. Summary", "2. Modules", "3. Verdict", "4. Knowledge base",
        "5. Fine-tuning", "6. AgenticOps", "7. Platform", "8. Known limits",
    ]
    source = REPORT.read_text(encoding="utf-8")
    index = INDEX.read_text(encoding="utf-8")
    missing = [section for section in required_sections if section not in source]
    if missing:
        raise SystemExit(f"missing report sections: {missing}")
    if sum(1 for line in index.splitlines() if line.startswith("| S")) != 21:
        raise SystemExit("screenshot inventory must contain exactly 21 caption rows")
    if not PDF.exists():
        raise SystemExit("generated PDF is missing")
    pages = len(fitz.open(PDF))
    if pages > 10:
        raise SystemExit(f"PDF has {pages} pages; maximum is 10")
    print(f"submission audit passed: {pages} PDF pages, 8 report sections, 21 screenshot captions")


if __name__ == "__main__":
    main()
