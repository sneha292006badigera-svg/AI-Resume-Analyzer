
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    HRFlowable
)
from io import BytesIO


def generate_pdf_report(
    resume_filename,
    job_description,
    keyword_coverage,
    matched_skills,
    missing_skills,
    additional_skills,
    section_results,
    suggestions
):
    """
    Generate a PDF report containing resume analysis results.
    """

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        fontSize=22,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#1F4E79"),
        spaceAfter=10
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontSize=14,
        textColor=colors.HexColor("#1F4E79"),
        spaceBefore=15,
        spaceAfter=8
    )

    normal_style = styles["BodyText"]

    story = []

    # Title
    story.append(
        Paragraph("AI Resume Analysis Report", title_style)
    )

    story.append(
        Paragraph(
            f"<b>Resume:</b> {resume_filename}",
            normal_style
        )
    )

    story.append(Spacer(1, 15))

    # Keyword coverage
    story.append(
        Paragraph("1. Keyword Coverage", heading_style)
    )

    story.append(
        Paragraph(
            f"<b>Job Description Keyword Coverage:</b> "
            f"{keyword_coverage}%",
            normal_style
        )
    )

    story.append(Spacer(1, 10))

    # Skill comparison
    story.append(
        Paragraph("2. Skill Comparison", heading_style)
    )

    skill_data = [
        ["Matched Skills", "Missing Skills", "Additional Skills"]
    ]

    max_length = max(
        len(matched_skills),
        len(missing_skills),
        len(additional_skills),
        1
    )

    for index in range(max_length):

        skill_data.append([
            matched_skills[index] if index < len(matched_skills) else "",
            missing_skills[index] if index < len(missing_skills) else "",
            additional_skills[index] if index < len(additional_skills) else ""
        ])

    skill_table = Table(
        skill_data,
        colWidths=[2.1 * inch, 2.1 * inch, 2.1 * inch]
    )

    skill_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E79")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6)
        ])
    )

    story.append(skill_table)

    # Section analysis
    story.append(
        Paragraph("3. Resume Section Analysis", heading_style)
    )

    section_data = [["Resume Section", "Status"]]

    for section, found in section_results.items():

        status = "Present" if found else "Missing"

        section_data.append([section, status])

    section_table = Table(
        section_data,
        colWidths=[3.5 * inch, 2.5 * inch]
    )

    section_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E79")),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 9),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("PADDING", (0, 0), (-1, -1), 6)
        ])
    )

    story.append(section_table)

    # Suggestions
    story.append(
        Paragraph("4. Improvement Suggestions", heading_style)
    )

    if suggestions:

        for index, suggestion in enumerate(suggestions, start=1):

            story.append(
                Paragraph(
                    f"{index}. {suggestion}",
                    normal_style
                )
            )

            story.append(Spacer(1, 5))

    else:

        story.append(
            Paragraph("No suggestions available.", normal_style)
        )

    # Job description
    story.append(
        Paragraph("5. Job Description", heading_style)
    )

    safe_job_description = (
        job_description
        .replace("&", "&amp;")
        .replace("<", "&lt;")
        .replace(">", "&gt;")
        .replace("\n", "<br/>")
    )

    story.append(
        Paragraph(safe_job_description, normal_style)
    )

    # Footer separator
    story.append(Spacer(1, 20))

    story.append(
        HRFlowable(
            width="100%",
            thickness=0.5,
            color=colors.grey
        )
    )

    document.build(story)

    pdf_bytes = buffer.getvalue()

    buffer.close()

    return pdf_bytes
