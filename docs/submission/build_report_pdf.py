"""Render the submission report from its Markdown source (requires reportlab)."""
import re
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer

HERE = Path(__file__).resolve().parent
SOURCE = HERE / "PROJECT_REPORT.md"
OUTPUT = HERE / "PROJECT_REPORT.pdf"


def render_text(text: str) -> str:
    text = re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", text)
    text = escape(text).replace("`", "")
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", text)


def main() -> None:
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="ReportBody", parent=styles["BodyText"], fontSize=9.5, leading=13, spaceAfter=8))
    story = []
    for block in SOURCE.read_text(encoding="utf-8").strip().split("\n\n"):
        lines = block.splitlines()
        if lines[0].startswith("# "):
            story.append(Paragraph(render_text(lines[0][2:]), styles["Title"]))
            story.append(Spacer(1, 12))
        elif lines[0].startswith("## "):
            story.append(Paragraph(render_text(lines[0][3:]), styles["Heading2"]))
        else:
            story.append(Paragraph(render_text(" ".join(lines)), styles["ReportBody"]))
    doc = SimpleDocTemplate(str(OUTPUT), pagesize=letter, leftMargin=48, rightMargin=48, topMargin=45, bottomMargin=45, title="Idea Generator with Go / No-Go — Project Report")

    def footer(canvas, document):
        canvas.saveState()
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.grey)
        canvas.drawRightString(letter[0] - 48, 25, f"Page {document.page}")
        canvas.restoreState()

    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    print(f"Generated {OUTPUT} from {SOURCE}")


if __name__ == "__main__":
    main()
