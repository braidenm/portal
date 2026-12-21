"""Canonical resume generator; mirror this source and PDF into Platform Demo."""

import argparse
from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import KeepTogether, PageBreak, Paragraph, SimpleDocTemplate, Spacer


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "public" / "resume" / "Braiden_Miller.pdf"
INK = colors.HexColor("#202C37")
ACCENT = colors.HexColor("#155B75")
MUTED = colors.HexColor("#4D5964")


def build_styles():
    body = ParagraphStyle("Body", fontName="Helvetica", fontSize=10, leading=14, textColor=INK, spaceAfter=6)
    return {
        "name": ParagraphStyle("Name", parent=body, fontName="Helvetica-Bold", fontSize=25, leading=29, spaceAfter=4),
        "title": ParagraphStyle("Title", parent=body, fontName="Helvetica-Bold", fontSize=11, leading=15, textColor=ACCENT),
        "contact": ParagraphStyle("Contact", parent=body, fontSize=9.2, leading=13, textColor=MUTED, spaceAfter=10),
        "section": ParagraphStyle("Section", parent=body, fontName="Helvetica-Bold", fontSize=10.5, leading=14,
                                  textColor=ACCENT, spaceBefore=12, spaceAfter=7, keepWithNext=True),
        "role": ParagraphStyle("Role", parent=body, fontName="Helvetica-Bold", fontSize=10.5, leading=14,
                               spaceAfter=2, keepWithNext=True),
        "company": ParagraphStyle("Company", parent=body, textColor=MUTED, spaceAfter=7, keepWithNext=True),
        "body": body,
        "bullet": ParagraphStyle("Bullet", parent=body, leftIndent=11, firstLineIndent=-9, spaceAfter=7),
        "skill": ParagraphStyle("Skill", parent=body, fontSize=9.6, leading=13.5, spaceAfter=5),
    }


def section(title, styles):
    return Paragraph(title.upper(), styles["section"])


def role(title, company, dates, items, styles):
    return [
        Paragraph(title, styles["role"]),
        Paragraph(f"{company} | {dates}", styles["company"]),
        *[Paragraph(f"- {item}", styles["bullet"]) for item in items],
    ]


def page_footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(doc.leftMargin, 0.30 * inch, "Braiden Miller | Backend Engineering")
    canvas.drawRightString(letter[0] - doc.rightMargin, 0.30 * inch, f"{doc.page} / 2")
    canvas.restoreState()


def build_resume(output=OUTPUT):
    styles = build_styles()
    output = Path(output)
    output.parent.mkdir(parents=True, exist_ok=True)
    doc = SimpleDocTemplate(
        str(output), pagesize=letter, leftMargin=0.65 * inch, rightMargin=0.65 * inch,
        topMargin=0.5 * inch, bottomMargin=0.6 * inch,
        title="Braiden Miller - Senior Backend Software Engineer",
        author="Braiden Miller", subject="Technical leadership, backend systems and AI-assisted engineering",
        invariant=1,
    )
    story = [
        Paragraph("Braiden J. Miller", styles["name"]),
        Paragraph("Senior Software Engineer | Technical Leadership &amp; Backend Systems", styles["title"]),
        Paragraph(
            "Golden, Colorado | (219) 743-2686 | "
            '<link href="mailto:braidenjamesmiller@gmail.com" color="#155B75">braidenjamesmiller@gmail.com</link><br/>'
            '<link href="https://www.braidenmiller.com" color="#155B75">braidenmiller.com</link> | '
            '<link href="https://www.linkedin.com/in/braiden-miller-64173015/" color="#155B75">LinkedIn</link> | '
            '<link href="https://github.com/braidenm" color="#155B75">github.com/braidenm</link>',
            styles["contact"],
        ),
        section("Summary", styles),
        Paragraph(
            "Technical lead and hands-on engineer building Java and Kotlin systems since 2019. Leads large projects "
            "with product and engineering teams, resolves difficult migration and performance problems, and gives teams "
            "reusable search libraries and API standards. Builds shared AI-assisted delivery workflows in personal projects. "
            "Brings 7+ years of prior multi-unit retail management and ownership from design through production.", styles["body"],
        ),
        section("Professional Experience", styles),
        *role("Senior Software Engineer II", "Pax8", "2022 - Present", [
            "Led technical planning with product and engineering teams, coached engineers, and delivered planned "
            "releases on schedule through phased work and explicit dependencies.",
            "Extracted multiple domains from a monolith into services and migrated millions of records while keeping "
            "old and new systems synchronized; verified parity and retained a tested path back to the original application.",
            "Replaced a search path taking more than 60 seconds with Elasticsearch, "
            "achieving sub-second results and enabling a relaunch.",
            "Designed an idempotent webhook platform using Kafka, DDD and CQRS. Load testing dispatched "
            "10,000 outbound calls in under 30 seconds; backpressure protected downstream services.",
            "Implemented Auth0 authentication and fine-grained authorization (FGA) for multi-tenant services.",
            "Secured sensitive data with tenant-level KMS encryption. Reduced redundant KMS calls by 90% "
            "through more efficient data use and just-in-time access.",
            "Established API design and review standards, documented contracts and boundary-focused tests so teams "
            "could build and review against consistent expectations.",
            "Built search capabilities using Lucene-syntax queries and semantic search.",
            "Applied Axon-based DDD/CQRS and ports and adapters, choosing modular monoliths or service extraction "
            "from domain boundaries and operational tradeoffs.",
            "Experimented with AI-assisted development on a pilot team and presented findings to the engineering organization.",
            "Established repeatable CI/CD, integration testing and observability patterns that support same-day "
            "production fixes for customer-reported defects. Used traces, metrics, SLOs and alerting to diagnose issues.",
        ], styles),
        PageBreak(),
        section("Professional Experience Continued", styles),
        *role("Software Engineer", "Zen Planner / Daxko", "2020 - 2022", [
            "Built greenfield microservices with CI/CD, contract tests and unit, integration and end-to-end coverage.",
            "Implemented Stripe-backed billing for proration, split funding, multiple locations, partial payments, "
            "refunds and varied subscription schedules.",
            "Integrated Kafka, webhooks, API gateways and documented public APIs across team and vendor boundaries.",
        ], styles),
        Spacer(1, 5),
        *role("Software Developer II", "NexGen Technologies", "2019 - 2020", [
            "Developed and optimized Java/Spring services in a large production application through design reviews "
            "and pair programming.",
            "Reduced monolith coupling by extracting reusable components and adding tests and APIs for incremental delivery.",
        ], styles),
        section("Technical Skills", styles),
        Paragraph("<b>Backend:</b> Java, Kotlin, Spring Boot, Axon Framework, REST, OpenAPI, DDD, CQRS, ports and adapters", styles["skill"]),
        Paragraph("<b>Data and messaging:</b> PostgreSQL, MongoDB, MySQL, Elasticsearch/OpenSearch, Kafka, Lucene, semantic search", styles["skill"]),
        Paragraph("<b>Identity and security:</b> Auth0, fine-grained authorization, tenant-level KMS encryption", styles["skill"]),
        Paragraph("<b>Cloud and delivery:</b> AWS, Terraform, Docker, Kubernetes, GitHub Actions, CI/CD", styles["skill"]),
        Paragraph("<b>Quality and operations:</b> Distributed tracing, metrics, SLOs, alerting, Honeycomb, contract/integration/load testing", styles["skill"]),
        Paragraph("<b>Frontend:</b> React, TypeScript, Angular (AngularJS 1.x and Angular 2+)", styles["skill"]),
        section("Personal Engineering & AI Delivery", styles),
        KeepTogether([
            Paragraph("Platform App Lab / Media Transfer &amp; Shared Agent Skills", styles["role"]),
            Paragraph(
                "Build and operate a self-hosted Kotlin/Spring Boot modular platform with a React client and "
                "Axon-backed domain lifecycles. Publish release-matched APIs, architecture decisions, feature "
                "examples and operational guidance.", styles["body"],
            ),
            Paragraph(
                "Package reusable agent skills, repository rules and specification-led workflows so other engineers "
                "can apply the same architecture, review and delivery practices across projects. Coordinate specialist "
                "agents on bounded tasks; check results with integration tests, browser journeys and release evidence.", styles["body"],
            ),
            Paragraph(
                '<link href="https://app.braidenmiller.com/about/developer/overview" color="#155B75">Architecture and APIs</link> | '
                '<link href="https://app.braidenmiller.com/about/developer/walkthroughs/media-removal" color="#155B75">Feature walkthrough</link> | '
                '<link href="https://app.braidenmiller.com/about/developer/delivery" color="#155B75">AI delivery workflow</link>', styles["skill"],
            ),
        ]),
        section("Education and Certifications", styles),
        Paragraph("<b>B.S., Business Management</b> | Western Governors University | 2017", styles["skill"]),
        Paragraph("<b>Full Stack Java Program</b> | Skill Distillery | 2019", styles["skill"]),
        Paragraph("Oracle Certified Associate, Java SE 8 Programmer I | CompTIA Project+", styles["skill"]),
    ]
    doc.build(story, onFirstPage=page_footer, onLaterPages=page_footer)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()
    build_resume(args.output)
    print(args.output)
