"""Build the bounded project report PDF from the T14 evidence summary."""
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "docs" / "submission" / "PROJECT_REPORT.pdf"


def build() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    styles = getSampleStyleSheet()
    title = ParagraphStyle("Title", parent=styles["Title"], alignment=TA_CENTER, fontSize=20, leading=24, spaceAfter=14)
    heading = ParagraphStyle("Heading", parent=styles["Heading1"], fontSize=14, leading=17, spaceBefore=4, spaceAfter=8, textColor=colors.HexColor("#17365d"))
    body = ParagraphStyle("Body", parent=styles["BodyText"], fontSize=9.2, leading=12, spaceAfter=7)
    small = ParagraphStyle("Small", parent=body, fontSize=8, leading=10)
    story = [Paragraph("Idea Generator with Go / No-Go", title), Paragraph("Evidence-bounded project report · T14", styles["Normal"]), Spacer(1, 0.25 * inch)]

    sections = [
        ("1. Summary and baseline", "The baseline was a contract-first multi-agent idea validator. T02–T13 add deterministic verdicts, shared schemas and persistence adapters, retrieval and ingestion controls, frontend scaffolding, AgenticOps, container/Kubernetes configuration, and fail-closed GitHub Actions/Jenkins delivery scripts. Local evidence is reproducible but is not equivalent to hosted acceptance evidence; partial service integrations and external evidence remain explicitly bounded."),
        ("2. Modules and architecture", "M1 is the public UI/gateway; M2 stores profiles and runs; M3 orchestrates; M4 scouts and M5 is the sole internet egress boundary; M6/M6i retrieve and ingest cards; M7–M10 analyze, generate, score, and train; M11 owns the deterministic verdict; M12 guards prompts and evidence; M13 records traces/evaluations; M14 delivers through CI/CD and Kubernetes."),
        ("3. Verdict design and evaluation", "Six dimensions are scored from 0–5: demand/pain, competition, differentiation, feasibility, risk, and learning. M11 applies hard gates, weights, confidence, and stability. Thresholds are T_go=70, T_no=50, and evidence floor 1.5. A 70.5 gated score is GO; a score below 50 is NO-GO; sensitivity can mark BORDERLINE. Four fixture cases improved from 0.75 to 1.00 accuracy. This is fixture-based evidence."),
        ("4. Knowledge base and retrieval", "Cards carry source, URL, timestamps, and deduplication keys; retrieval returns evidence IDs and citations. The local gate ran 20 synthetic queries with recall@k 1.00 and citation rate 1.00. The required genuine corpus of at least 1,500 cards from at least three public sources is pending external evidence and is not replaced by the synthetic fixture."),
        ("5. Fine-tuning", "The M10t scaffold defines dataset preparation, hand-check flags, LoRA/QLoRA settings, evaluation hooks, and a hosted-model fallback contract. The required real 300-example dataset, 60 independent human checks, base/fine-tuned/hosted comparison, and non-improvement case remain pending external evidence. Synthetic rows and flags are not represented as human review."),
        ("6. AgenticOps", "M13 stores cost, latency, token counts, retries, cache hits, errors, model, and rubric version. Budgets, prompt registry, replay evaluation, drift reporting, and an aggregate dashboard are implemented locally. The replay harness passed 2/2 fixture cases. Automatic M1/M3 trace streaming and hosted dashboard screenshots remain partial/pending."),
        ("7. Platform and measurement", "Actions covers Ruff, Mypy, unit/contract tests, retrieval and AgenticOps gates, frontend checks, Compose/Kubernetes validation, and Docker/security hooks. Jenkins has fail-closed delivery, immutable image-tag binding, rollback logic, and nightly evaluation configuration. Manifests define probes, resources, ConfigMaps, Jobs, and M5-only egress. Locally 103 Python tests and 7 frontend tests passed; frontend lint/typecheck/build passed; Compose parsed. Ruff reports 42 pre-existing errors, Mypy is blocked by hyphenated service package names, and Docker/Kubernetes access was unavailable."),
        ("8. Known limits and next steps", "Limits are partial production service integrations, synthetic retrieval/training fixtures, unavailable live infrastructure, missing hosted screenshots, and pending signatures. Next steps are to capture external evidence, collect genuine KB/training datasets, resolve Ruff/Mypy findings, run measured Kubernetes load tests, complete gateway wiring, obtain signatures, and merge through protected dev and main."),
    ]

    for index, (heading_text, text) in enumerate(sections):
        story.append(Paragraph(heading_text, heading))
        story.append(Paragraph(text, body))
        if index == 1:
            story.append(Paragraph("Architecture flow", styles["Heading2"]))
            diagram = Table([["M1 UI/Gateway", "M2/M3", "M4/M5/M6", "M7–M10", "M11/M12", "M13/M14"]], colWidths=[1.0 * inch] * 6)
            diagram.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), colors.HexColor("#d9eaf7")), ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#17365d")), ("INNERGRID", (0, 0), (-1, -1), 0.25, colors.white), ("FONTSIZE", (0, 0), (-1, -1), 7), ("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
            story.append(diagram)
            story.append(Spacer(1, 0.12 * inch))
        if index == 6:
            story.append(Paragraph("Evidence status", styles["Heading2"]))
            status = [["Category", "Result"], ["Local automated checks", "LOCAL VERIFIED"], ["Synthetic retrieval/verdict/replay", "FIXTURE-BASED"], ["Hosted CI/CD, Docker, Kubernetes", "PENDING EXTERNAL EVIDENCE"], ["1,500-card KB and 300/60 training", "PENDING EXTERNAL EVIDENCE"]]
            table = Table(status, colWidths=[2.5 * inch, 3.5 * inch])
            table.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#17365d")), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white), ("GRID", (0, 0), (-1, -1), 0.35, colors.grey), ("FONTSIZE", (0, 0), (-1, -1), 8), ("VALIGN", (0, 0), (-1, -1), "TOP")]))
            story.append(table)
    story.append(Spacer(1, 0.2 * inch))
    story.append(Paragraph("Traceability: docs/architecture, docs/reports, ADR-001–003, docs/AI_USAGE_LOG.md, and docs/CONTRIBUTIONS.md. Screenshots are a separate 21-item appendix indexed in docs/reports/README.md.", small))

    def footer(canvas, document):
        canvas.saveState()
        canvas.setFont("Helvetica", 8)
        canvas.setFillColor(colors.grey)
        canvas.drawString(0.65 * inch, 0.4 * inch, "Idea Validator · T14 · evidence-bounded")
        canvas.drawRightString(letter[0] - 0.65 * inch, 0.4 * inch, f"Page {document.page}")
        canvas.restoreState()

    doc = SimpleDocTemplate(str(OUTPUT), pagesize=letter, rightMargin=0.65 * inch, leftMargin=0.65 * inch, topMargin=0.55 * inch, bottomMargin=0.65 * inch, title="Idea Generator with Go / No-Go — Project Report")
    doc.build(story, onFirstPage=footer, onLaterPages=footer)


if __name__ == "__main__":
    build()
    print(OUTPUT)
