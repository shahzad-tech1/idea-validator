"""Verify DOCX structure, authentic image bytes, PDF layout and package hashes."""

import hashlib
import json
import zipfile
from pathlib import Path

import pymupdf
from docx import Document

root = Path(__file__).resolve().parents[1] / "docs/submission/final"
document = Document(root / "FINAL_PROJECT_REPORT.docx")
for name in [
    "evidence-index.json",
    "github-evidence-index.json",
    "recorded-response-index.json",
]:
    index = json.loads((root / "screenshots" / name).read_text(encoding="utf-8"))
    for row in index:
        if row.get("file") and row.get("sha256"):
            actual = hashlib.sha256(
                (root / "screenshots" / row["file"]).read_bytes()
            ).hexdigest()
            assert actual == row["sha256"], f'Capture hash mismatch: {row["file"]}'
allowed = {
    hashlib.sha256(p.read_bytes()).hexdigest()
    for p in (root / "screenshots").glob("*.png")
}
allowed.add(
    hashlib.sha256((root / "architecture-diagram.png").read_bytes()).hexdigest()
)
allowed.add(
    hashlib.sha256((root / "provisional-training-loss.png").read_bytes()).hexdigest()
)
with zipfile.ZipFile(root / "FINAL_PROJECT_REPORT.docx") as archive:
    images = [name for name in archive.namelist() if name.startswith("word/media/")]
    unmatched = [
        name
        for name in images
        if hashlib.sha256(archive.read(name)).hexdigest() not in allowed
    ]
assert not unmatched, f"Unverified embedded images: {unmatched}"
pdf = pymupdf.open(root / "FINAL_PROJECT_REPORT.pdf")
appendix = [
    index + 1
    for index, page in enumerate(pdf)
    if "Appendix A. Authentic screenshot evidence" in page.get_text() and index > 0
]
assert appendix and appendix[0] - 1 <= 10, f"Main report exceeds 10 pages: {appendix}"
assert all(
    len(page.get_text().strip()) > 30 for page in pdf
), "Unexpected blank PDF page"
result = {
    "docx_opens": True,
    "embedded_images": len(images),
    "unverified_images": unmatched,
    "pdf_pages": len(pdf),
    "main_report_pages": appendix[0] - 1,
    "narrative_limit_passed": True,
    "screenshot_bytes_preserved": True,
}
(root / "package-verification.json").write_text(
    json.dumps(result, indent=2), encoding="utf-8", newline="\n"
)
hashes = {
    p.relative_to(root).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
    for p in root.rglob("*")
    if p.is_file()
    and "render-inspection" not in p.parts
    and p.suffix != ".log"
    and p.name != "submission-hashes.json"
}
(root / "submission-hashes.json").write_text(
    json.dumps(hashes, indent=2), encoding="utf-8", newline="\n"
)
print(json.dumps(result, indent=2))
