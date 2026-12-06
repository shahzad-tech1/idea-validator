"""Build the submission document from measured artifacts and real captures.

Architecture figures are explicitly labelled diagrams. Screenshot bytes are
embedded unchanged, with captured timestamps and hashes in the evidence index.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import xml.etree.ElementTree as ET
from pathlib import Path

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/submission/final"
SOURCE = Path("D:/SCD_Project")


def load(path, default=None):
    return (
        json.loads(path.read_text(encoding="utf-8-sig")) if path.exists() else default
    )


def table(doc, headers, rows):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Light Shading Accent 1"
    for cell, text in zip(t.rows[0].cells, headers):
        cell.text = str(text)
    for values in rows:
        for cell, text in zip(t.add_row().cells, values):
            cell.text = str(text)
    return t


def section(doc, title, text):
    doc.add_heading(title, level=2)
    doc.add_paragraph(text)


def diagram():
    image = Image.new("RGB", (1350, 690), "white")
    draw = ImageDraw.Draw(image)
    font = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 24)
    small = ImageFont.truetype("C:/Windows/Fonts/arial.ttf", 21)
    nodes = {
        "M1 UI + API": (30, 230, 255, 330),
        "M2 Postgres / Redis": (30, 460, 305, 550),
        "M3 workflow": (370, 230, 610, 330),
        "M6 / M6i retrieval": (760, 40, 1050, 130),
        "M5 public fetch": (760, 160, 1050, 220),
        "M8 generation": (760, 260, 1050, 320),
        "M9 / optional M10": (760, 360, 1050, 430),
        "M11 verdict": (760, 470, 1050, 540),
        "M13 telemetry": (370, 570, 640, 650),
    }
    for label, box in nodes.items():
        draw.rounded_rectangle(
            box, radius=10, fill="#eef3f8", outline="#36526d", width=2
        )
        draw.text((box[0] + 12, box[1] + 20), label, font=font, fill="#132536")
    for end in [(760, 85), (760, 290), (760, 395), (760, 505)]:
        draw.line([(610, 280), (680, 280), (680, end[1]), end], fill="#36526d", width=3)
        draw.polygon(
            [(end[0], end[1]), (end[0] - 12, end[1] - 6), (end[0] - 12, end[1] + 6)],
            fill="#36526d",
        )
    draw.line([(255, 280), (370, 280)], fill="#36526d", width=3)
    draw.line([(140, 330), (140, 460)], fill="#36526d", width=3)
    draw.line([(490, 330), (490, 570)], fill="#36526d", width=3)
    draw.line([(905, 130), (905, 160)], fill="#36526d", width=3)
    draw.text(
        (30, 15),
        "Implemented request flow — architecture diagram, not a screenshot",
        font=small,
        fill="#132536",
    )
    draw.text((1090, 65), "Public APIs", font=small, fill="#132536")
    draw.line([(1050, 190), (1230, 190), (1230, 100)], fill="#36526d", width=3)
    path = OUT / "architecture-diagram.png"
    image.save(path)
    return path


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    doc = Document()
    sec = doc.sections[0]
    sec.page_width, sec.page_height = Inches(8.27), Inches(11.69)
    sec.top_margin = sec.bottom_margin = Inches(0.58)
    sec.left_margin = sec.right_margin = Inches(0.65)
    normal = doc.styles["Normal"]
    normal.font.name = "Calibri"
    normal.font.size = Pt(11)
    normal.paragraph_format.space_after = Pt(5)
    for name, size in [("Title", 25), ("Heading 1", 17), ("Heading 2", 12)]:
        doc.styles[name].font.name = "Calibri"
        doc.styles[name].font.size = Pt(size)
        doc.styles[name].font.color.rgb = RGBColor.from_string("214B6B")
    sec.header.paragraphs[
        0
    ].text = "CS4032 · Idea Generator with Go / No-Go · Evidence-backed submission"
    footer = sec.footer.paragraphs[0]
    footer.alignment = 2
    footer.add_run("Page ")
    field = OxmlElement("w:fldSimple")
    field.set(qn("w:instr"), "PAGE")
    footer._p.append(field)
    head = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True
    ).strip()
    tests = OUT / "test-results.xml"
    test_summary = (
        "Current test execution pending; historical results are not substituted."
    )
    if tests.exists():
        tree = ET.parse(tests).getroot()
        suites = list(tree.iter("testsuite"))
        test_summary = "; ".join(
            f"{s.get('tests')} tests, {s.get('failures')} failures, {s.get('errors')} errors, {s.get('skipped')} skipped, {s.get('time')} seconds"
            for s in suites
        )
    doc.add_heading("Idea Generator with Go / No-Go", 0)
    doc.add_paragraph(
        "Final Project Report | CS4032 Software Construction and Development"
    )
    doc.add_paragraph("FAST-NUCES · Department of Software Engineering")
    table(
        doc,
        ["Team member", "Roll number", "Responsibility"],
        [
            [
                "Muhammad Ali",
                "24i-3158",
                "Architecture, backend, agent workflows and integration",
            ],
            [
                "Shahzad Ahmad",
                "24i-3090",
                "Frontend, knowledge base, database and infrastructure",
            ],
        ],
    )
    doc.add_heading("Contents", 1)
    for text in [
        "1. Summary, objectives and requirements",
        "2. Architecture, database, APIs and modules",
        "3. Evidence collection and semantic retrieval",
        "4. Scoring, rubrics and data",
        "5. Fine-tuning, evaluation and serving",
        "6. Frontend and security",
        "7. Docker, Kubernetes and delivery",
        "8. Tests and retrieval evaluation",
        "9. Compliance, contributions and limitations",
        "Appendix A. Authentic screenshot evidence",
    ]:
        doc.add_paragraph(text)
    doc.add_paragraph(
        "Prepared 6 December 2026, Asia/Karachi. Main report: ten deliberately separated pages including this cover. Screenshot appendix follows. Evidence status distinguishes measured, implemented, historical and blocked items."
    )
    doc.add_paragraph(
        "Repository: https://github.com/shahzad-tech1/idea-validator\nAudited code baseline: "
        + head
        + "\nUncommitted submission changes are identified in FINAL_STATUS.md; CI must be verified for the final pushed SHA."
    )
    doc.add_page_break()
    doc.add_heading("1. Summary and requirements", 1)
    section(
        doc,
        "Executive summary",
        "The system helps students discover and validate project ideas using public evidence and a deterministic verdict engine. The local application supports authentication, profiles, Discover, Validate, history and operational views. Authentic browser captures accompany this report. Secure Kubernetes delivery and statistically meaningful numeric scoring remain incomplete.",
    )
    section(
        doc,
        "Introduction and problem statement",
        "Students need to assess scope, competition, evidence and practical feasibility before choosing projects. A plausible idea is not evidence of demand. The design separates source retrieval, bounded agent reasoning, scoring and the final code-based decision.",
    )
    section(
        doc,
        "Objectives",
        "Collect attributable public records; return source-linked evidence; tailor project suggestions to student time, skills and compute; explain insufficient evidence; preserve version history; expose operational traces; deliver reproducible containers and protected CI.",
    )
    section(
        doc,
        "Functional requirements",
        "U1 authentication/profile; U2 Discover; U3 live progress; U4 budget approval; U5 Validate and clarification; U6 verdict card; U7 what-if; U8 challenge; U9 history/comparison; U10 honest abstention. Existing tests and screenshots establish different subsets; budget and full deployed end-to-end acceptance are not inferred from scaffolding.",
    )
    section(
        doc,
        "Non-functional requirements",
        "Schema validation, credential confidentiality, public-data restrictions, M5-controlled egress, bounded retries and timeouts, non-root containers, health/readiness probes, version-aware caching and repeatable ingestion. Kubernetes NetworkPolicy enforcement requires live verification.",
    )
    section(
        doc,
        "Technology stack",
        "Python/FastAPI/Pydantic, SQLAlchemy/Alembic, PostgreSQL/Redis, React/TypeScript/Vite, SQLite evidence/vector caches, MiniLM ONNX embeddings, Qwen2.5/PEFT QLoRA, Docker, Kubernetes/Minikube, Jenkins and GitHub Actions.",
    )
    doc.add_page_break()
    doc.add_heading("2. Architecture and module implementation", 1)
    doc.add_picture(str(diagram()), width=Inches(6.8))
    doc.add_paragraph(
        "Figure D1. Architecture diagram derived from implemented service calls. M10 is optional and artifact-dependent; tracing was added in this continuation and must be verified in the running stack."
    )
    section(
        doc,
        "System and microservices architecture",
        "M1 is the public entrance. M3 coordinates evidence retrieval, generation, scoring and M11. M5 performs public fetches; M6i collects and persists cards. M13 receives operational metadata. M14 describes delivery infrastructure, not another application HTTP service.",
    )
    table(
        doc,
        ["Modules", "Implemented responsibility", "Acceptance limitation"],
        [
            [
                "M1–M3",
                "UI/gateway, persistence, workflow execution",
                "Budget/clarification and durable run behavior need broader acceptance",
            ],
            [
                "M4–M7",
                "Scouts, fetch controls, retrieval, ingestion, niche analysis",
                "Source breadth and live quality vary",
            ],
            [
                "M8–M12",
                "Generation, scorers, model endpoint, verdict, guardrails",
                "Model numeric accuracy is unvalidated",
            ],
            [
                "M13–M14",
                "Telemetry/dashboard; Docker/CI/deployment files",
                "Secure cluster and Jenkins acceptance pending",
            ],
        ],
    )
    section(
        doc,
        "Database and API design",
        "The schema models users, profiles, ideas, versions, verdicts, scores, approvals, traces, conversations, cards, sources, niches, statistics and ingestion runs. Alembic defines migrations. Gateway routes expose auth, profile, discover/validate, run progress, ideas, revisions, comparison and metrics. Internal schemas cover search, scoring, verdicts, checks and traces.",
    )
    doc.add_page_break()
    doc.add_heading("3. Evidence collection and semantic retrieval", 1)
    section(
        doc,
        "Evidence collection and provenance",
        "The frozen snapshot contains 1,500 cards: 500 each labelled Hacker News, YC and GitHub. Snapshot checksum and converter checks are reproducible. Historical provider response bodies were not retained, limiting independent provenance reconstruction. Public metadata is not proof of demand.",
    )
    section(
        doc,
        "Live providers",
        "HN and Stack Exchange collection use M5 /fetch. The continuation isolates provider failures, honors Stack Exchange backoff, uses canonical source URLs and requests body text. Existing local GitHub/Crossref work was detected and preserved. Actual provider success and website citations are recorded in evidence-index files; unavailable providers are not replaced with invented records.",
    )
    section(
        doc,
        "Semantic search and ranking",
        "MiniLM ONNX creates normalized passage vectors with a model-hash-keyed SQLite cache. Ranking combines similarity with conservative topic checks. Source URLs and repeated passages are deduplicated. Original evidence substrings are retained; semantic similarity does not establish factual entailment or business demand.",
    )
    section(
        doc,
        "Agentic AI workflow",
        "Discover retrieves evidence, generates bounded candidates, scores and invokes M11; Validate scores a submitted idea. Missing evidence produces abstention. HTTP errors and model unavailability must be visible as limitations. The active workflow is distinct from more extensive state-machine helper implementations.",
    )
    section(
        doc,
        "Live observations",
        "Fresh website Discover completed with nine Stack Overflow URLs and one Hacker News URL for the technical query. The provider endpoint returned HTTP 200 through M5. Authentication, saved profile, Validate, history, AgenticOps and Swagger were captured directly. Six fresh domain searches returned 4, 8, 4, 8, 10 and 1 items in approximately 1.1–1.8 seconds; these new results are unlabelled. The unsupported query returning one item remains a relevance limitation.",
    )
    doc.add_page_break()
    doc.add_heading("4. Scoring, validation and dataset preparation", 1)
    section(
        doc,
        "Scoring rubric and deterministic verdict",
        "Six dimensions: demand/pain, competition, differentiation, feasibility, risk and learning. Scores span 0–5 with confidence/evidence IDs. M11 applies evidence, feasibility, risk and duplicate gates before weights and confidence. Starting thresholds are GO 70, NO-GO below 50 and floor 1.5.",
    )
    section(
        doc,
        "Worked example and sensitivity",
        "Portfolio weights 15/15/15/25/10/20 and scores 3.5/2/3/4/3.5/4.5 give 70.5. Reducing feasibility weight by 20% yields approximately 69.9: GO is borderline. Raising competition from 2 to 3 gives 73.5 and approximately 73.1 under that perturbation. These are assignment/unit-test examples, not empirical business outcomes.",
    )
    section(
        doc,
        "Evidence-based explanations",
        "Every positive-confidence score must cite supplied evidence IDs. A plausible model explanation without supporting evidence cannot pass the evidence gate. The provisional model and deterministic fallback preserve insufficient-evidence behavior; no positive business judgment is created to make a demonstration look successful.",
    )
    section(
        doc,
        "Dataset preparation",
        "The recorded training run used 237 eligible rows from a 240-row draft (60 curated plus 180 rule-teacher rows). It does not satisfy the required 300 hosted-labelled examples and 60 genuine hand checks. A separate 300-scorer draft has 1,800 abstention targets; provenance classification is not label approval.",
    )
    section(
        doc,
        "Verdict tuning",
        "Historical four-case fixture accuracy changed from 3/4 to 4/4. That is synthetic fixture evidence, not Guide §10 evaluation on a human-labelled population. Human-grounded before/after confusion matrices remain unavailable. Retain the fixture JSON separately and label it accordingly.",
    )
    fixture = load(OUT / "fixture-verdict-tuning.json")
    if fixture:
        doc.add_paragraph(
            "Historical fixture confusion matrices: rows are reference labels; columns in each vector are GO, PIVOT, NO-GO, INSUFFICIENT EVIDENCE."
        )
        labels = fixture["before"]["labels"]
        table(
            doc,
            ["Reference", "Before vector", "After vector"],
            [
                [
                    label,
                    ", ".join(
                        str(fixture["before"]["matrix"][label][col]) for col in labels
                    ),
                    ", ".join(
                        str(fixture["after"]["matrix"][label][col]) for col in labels
                    ),
                ]
                for label in labels
            ],
        )
    doc.add_page_break()
    doc.add_heading("5. Fine-tuning, evaluation and M10 serving", 1)
    section(
        doc,
        "Hosted labeling and human review",
        "Nine recovered hosted drafts are documented, with incomplete responses preserved separately. The fine-tuning records contain zero established human-reviewed training examples. The retrieval labels are a separate task and cannot satisfy training review requirements. No new paid API calls or fabricated hosted labels are used.",
    )
    section(
        doc,
        "Fine-tuning methodology and hardware",
        "Recorded provisional QLoRA used Qwen2.5-1.5B-Instruct, learning rate 0.0002, three epochs, gradient accumulation 8, maximum length 1,024, 90 optimizer steps and 513.92 seconds. Recorded peak allocated GPU memory was 3,304.59 MiB. These are saved run measurements, not current GPU-utilization screenshots.",
    )
    table(
        doc,
        ["Measure, 60 held-out draft rows", "Base", "Provisional tuned"],
        [
            ["Valid JSON / score schema", "0/60", "60/60"],
            [
                "Positive-confidence dimensions",
                "0 measured valid",
                "0; 360 abstentions",
            ],
            ["Mean latency", "14,450.14 ms", "24,318.72 ms"],
            ["MAE / within-one accuracy", "Unavailable", "Unavailable"],
            ["Cited evidence IDs", "0", "0"],
            ["Cost per assessed score", "Unavailable", "Unavailable"],
        ],
    )
    section(
        doc,
        "Model comparison and non-improvement case",
        "The tuned model improved format compliance but was slower and did not demonstrate numeric assessment. Its 91.67% exact draft-structure match is not numeric-score accuracy. A recorded 128-token run truncated outputs. Hosted comparison on a hand-checked evaluation set remains unavailable.",
    )
    section(
        doc,
        "M10 model serving",
        "A fresh localhost GPU inference with the preserved adapter returned HTTP 200, six abstaining dimensions and no positive-confidence scores in 96.11 seconds. The isolated GPU environment resolved an initial optional torchvision conflict. The optional model-verification overlay then completed a real website Validate run through M10, producing INSUFFICIENT EVIDENCE. The default Docker M10 still lacks mounted weights; the GPU host route is a local verification configuration, not Kubernetes model deployment. No retraining or numeric-quality success is claimed.",
    )
    plot = OUT / "provisional-training-loss.png"
    if plot.exists():
        doc.add_picture(str(plot), width=Inches(3.8))
        doc.add_paragraph(
            "Figure D2. Recorded provisional training-loss plot from the preserved run; a plot, not a screenshot or held-out quality result."
        )
    doc.add_page_break()
    doc.add_heading("6. Frontend, AgenticOps and security", 1)
    section(
        doc,
        "Frontend implementation",
        "React provides authentication, persisted profile input, Discover/Validate, progress, verdict cards, evidence URLs, history, comparison and revision forms. Runtime API configuration is exposed through config.js. Browser screenshots use a disposable local demonstration account; passwords and tokens are excluded.",
    )
    section(
        doc,
        "Agent execution and operations",
        "M13 provides SQLite trace storage, budget checks, prompt registry, drift calculation and dashboard endpoints. Live verification recorded eleven actual events from two runs; a sample trace is included. Delivery has a bounded timeout and safe metadata. Token/cost zeros are defaults, not measured usage; latency fields are incomplete. Empty evaluation/drift panels are unavailable, not successful evaluations.",
    )
    section(
        doc,
        "Authentication and application security",
        "Gateway authentication, rate limiting, input validation, schema checks and untrusted-text guardrails are implemented. Only M5 is permitted to fetch public sources by design; transport checks restrict schemes, destinations, size and robots policy. NetworkPolicy runtime enforcement remains unverified while the cluster is stopped.",
    )
    section(
        doc,
        "Jenkins and Kubernetes credential incident",
        "Jenkins was stopped and hardened with a private realm, explicit administration permissions, CSRF and localhost binding. A Minikube system:masters client certificate was exposed and remains valid until trust rotation. Jenkins and Minikube are kept stopped during backup. Credentials, kubeconfigs, certificates and security backups are excluded from this package.",
    )
    section(
        doc,
        "Recovery and remaining security gate",
        "Restricted Jenkins, focused recovery and full Minikube archives passed gzip verification and SHA-256 hashing; focused recovery also passed extraction. Backups remain outside the submission. Rotation notes are an outline; actual certificate paths are /var/lib/minikube/certs. No full cluster restore rehearsal, certificate revocation or secure deployment completion is claimed. Limited remaining space constrains a full rehearsal.",
    )
    doc.add_page_break()
    doc.add_heading("7. Containerization, Kubernetes and delivery", 1)
    section(
        doc,
        "Docker containerization",
        "Per-module Dockerfiles and Compose wire PostgreSQL, Redis and application services. Existing local images are reused to avoid unnecessary downloads. The fresh local stack reported fifteen healthy containers. Startup health does not prove every workflow or model dependency is ready.",
    )
    section(
        doc,
        "Kubernetes architecture and deployment",
        "Manifests define the idea-validator namespace, ConfigMaps, Secret templates, services/deployments, PostgreSQL/Redis storage, CronJobs, probes, resources and NetworkPolicies. Minikube is a single-node Docker-driver cluster. Current rollout, rollback, pod readiness and egress enforcement are not established by this overnight submission run.",
    )
    section(
        doc,
        "Resource measurements",
        "Requests/limits in manifests are initial estimates. No current kubectl top measurements were collected using the exposed credential. Saved volumes and application data are preserved. The secured environment must be restored before load-derived sizing and network enforcement are accepted.",
    )
    section(
        doc,
        "Jenkins CI/CD pipeline",
        "Jenkinsfile defines checkout, tests, image build/scan, registry push, Kubernetes deploy, smoke and rollback plus nightly evaluation. Configuration existence is separate from successful execution. Jenkins remains stopped until its cluster credential can be replaced and the old certificate invalidated. Missing dashboard captures are explicitly marked blocked.",
    )
    section(
        doc,
        "GitHub Actions and protected integration",
        "PR34 was reviewed and merged into dev with successful checks. New continuation changes use a branch from current dev; their final SHA, PR and CI status must be read from FINAL_STATUS.md. No direct protected-branch pushes or self-approval substitute for required peer review.",
    )
    doc.add_page_break()
    doc.add_heading("8. Testing and retrieval evaluation", 1)
    section(
        doc,
        "Testing methodology and actual results",
        test_summary
        + " Tests exercise contracts, guardrails, deterministic verdicts, workflow behavior and local data. Optional real-model checks may be skipped if artifacts are not configured. JUnit XML records the exact current run; historical counts belong to their original revisions.",
    )
    section(
        doc,
        "Website demonstrations and screenshots",
        "All screenshot figures in Appendix A are direct Playwright captures from the real website or public GitHub pages. No request mocking, injected response data, replaced DOM content or fabricated terminal panels are used. Page errors and empty states are retained and interpreted honestly. Evidence indexes include source URLs, timestamps and SHA-256 hashes.",
    )
    section(
        doc,
        "Retrieval relevance review",
        "The frozen six-query artifact contains 20 results across four nonempty cases. Ali and Shahzad agree on 19/20 labels (95%); Cohen’s kappa is approximately 0.897. Health rank 5 remains a disagreement. Shahzad confirmed an assisted draft after seeing it, so this is not a blinded independent-review study.",
    )
    table(
        doc,
        ["Metric", "Ali labels", "Shahzad labels"],
        [
            ["Strict macro precision@5, all six queries", "13.33%", "10.00%"],
            ["Strict macro precision@10, all six queries", "8.33%", "6.67%"],
            [
                "Conditional returned-item precision, first 5, four cases",
                "35.00%",
                "30.00%",
            ],
            [
                "Conditional returned-item precision, first 10, four cases",
                "33.33%",
                "30.56%",
            ],
        ],
    )
    section(
        doc,
        "Interpretation",
        "Strict precision divides relevant items by five or ten per query, counting missing ranks as nonrelevant. Earlier reports used only returned items as the denominator and overstated those values as P@k. The conditional figures remain informative but are renamed. No final adjudicated metric is asserted, and this six-query exercise does not satisfy the mandatory 20-query human evaluation.",
    )
    doc.add_page_break()
    doc.add_heading("9. Compliance and handover", 1)
    section(
        doc,
        "Challenges and implemented solutions",
        "Storage was recovered without deleting volumes or models; Docker was recovered by restarting its stalled processes; restricted backups preserve security recovery state. Retrieval provider failures are isolated, canonical citations and backoff are tested, trace delivery is added, and report metric/provenance mistakes are corrected.",
    )
    table(
        doc,
        ["Requirement group", "Status / next verification"],
        [
            [
                "Schemas, deterministic verdict, API/UI components",
                "Implemented; current tests and screenshots in package",
            ],
            [
                "1,500 cards / three sources",
                "Snapshot present; historical raw responses unavailable",
            ],
            [
                "Twenty-query real retrieval evaluation",
                "Partial; synthetic gate plus six-query review",
            ],
            [
                "300 examples / 60 human checks / model comparison",
                "Provisional / incomplete",
            ],
            [
                "AgenticOps and M10 integration",
                "Implemented in part; current live checks recorded separately",
            ],
            [
                "Secure Kubernetes/Jenkins delivery",
                "Blocked by credential rotation and recovery checks",
            ],
            [
                "Final protected release and signatures",
                "Requires peer review and actual student signatures",
            ],
        ],
    )
    section(
        doc,
        "Individual contributions",
        "Ali: 24i-3158; Shahzad: 24i-3090. Authored/reviewed commit and PR records are included separately. Git authorship alone cannot prove effort. Approximate hours and signatures remain for each student to supply; they are never generated.",
    )
    section(
        doc,
        "Known limitations and future improvements",
        "Complete numeric evidence labels and human reviews before retraining; verify model serving and budgets end to end; broaden relevant source coverage; adjudicate review differences; complete 20-query real evaluation; restore secure deployment and perform measured resource/NetworkPolicy/rollback tests.",
    )
    section(
        doc,
        "Conclusion",
        "The package presents working components and observed runs alongside explicit security, scoring and acceptance gaps. It is evidence-backed partial completion, not a claim that every assignment requirement has passed.",
    )
    section(
        doc,
        "References and appendices",
        "Primary: PDF Project.pdf, §6 (report/screenshot requirements); PDF Project_Guide.pdf, §§6–11 (training, evaluation, CI and deployment). Repository: github.com/shahzad-tech1/idea-validator. Also see FINAL_STATUS.md, compliance checklist, JUnit XML, model evaluation JSON and screenshot evidence indexes. Appendix A contains only authentic screenshots.",
    )
    doc.add_page_break()
    doc.add_heading("Appendix A. Authentic screenshot evidence", 1)
    index = load(OUT / "screenshots/evidence-index.json", [])
    index += load(OUT / "screenshots/recorded-response-index.json", [])
    model_workflow = load(OUT / "live-model-workflow-observation.json", {})
    if model_workflow.get("run", {}).get("status") == "completed":
        for name in ["13-model-workflow.png", "13b-model-verdict.png"]:
            if (OUT / "screenshots" / name).exists():
                index.append(
                    {
                        "file": name,
                        "caption": "Actual website Validate run through the preserved M10 adapter; the result abstains. See live-model-workflow-observation.json.",
                        "url": model_workflow["url"],
                        "captured_at": model_workflow["captured_at"],
                        "requirement": "M10,U5,U6,U10",
                    }
                )
    github = load(OUT / "screenshots/github-evidence-index.json", [])
    figure = 0
    for row in index + github:
        file = OUT / "screenshots" / row.get("file", "")
        if not file.is_file():
            continue
        if row.get("status", 200) != 200:
            continue
        if figure:
            doc.add_page_break()
        figure += 1
        doc.add_heading("Figure " + str(figure) + ". " + file.stem.replace("-", " "), 2)
        with Image.open(file) as im:
            w, h = im.size
        width = min(6.9, 8.1 * w / h)
        doc.add_picture(str(file), width=Inches(width))
        doc.add_paragraph(
            row.get(
                "caption", "Actual public GitHub page captured directly in Chromium."
            )
        )
        doc.add_paragraph(
            "Requirement: "
            + row.get("requirement", "M14 / CI evidence")
            + ". Source: "
            + row["url"]
        )
        doc.add_paragraph(
            "Captured: "
            + row["captured_at"]
            + ". Verification: "
            + (
                "HTTP "
                + str(row["status"])
                + "; inspect visible page for historical run status."
                if "status" in row
                else "Actual browser state; completion claims are limited to the accompanying observation record."
            )
        )
    doc.save(OUT / "FINAL_PROJECT_REPORT.docx")
    manifest = {
        p.relative_to(OUT).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
        for p in OUT.rglob("*")
        if p.is_file()
        and "render-inspection" not in p.parts
        and p.suffix != ".log"
        and p.suffix not in {".pdf"}
        and p.name != "submission-hashes.json"
    }
    (OUT / "submission-hashes.json").write_text(
        json.dumps(manifest, indent=2), encoding="utf-8"
    )
    print(
        "Saved",
        OUT / "FINAL_PROJECT_REPORT.docx",
        "with",
        figure,
        "authentic screenshot figures",
    )


if __name__ == "__main__":
    main()
