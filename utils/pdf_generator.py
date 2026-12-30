
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib import colors
import os


def generate_pdf(report_text, filename="research_report.pdf"):

    output_folder = "outputs"
    os.makedirs(output_folder, exist_ok=True)

    file_path = os.path.join(output_folder, filename)

    document = SimpleDocTemplate(
        file_path,
        pagesize=A4,
        rightMargin=0.7 * inch,
        leftMargin=0.7 * inch,
        topMargin=0.7 * inch,
        bottomMargin=0.7 * inch
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "CustomTitle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        textColor=colors.darkblue,
        spaceAfter=20
    )

    heading_style = styles["Heading2"]
    body_style = styles["BodyText"]

    story = []

    for line in report_text.split("\n"):

        line = line.strip()

        if not line:
            story.append(Spacer(1, 8))
            continue

        if line.startswith("# "):
            story.append(Paragraph(line[2:], title_style))

        elif line.startswith("## "):
            story.append(Paragraph(line[3:], heading_style))

        else:
            story.append(Paragraph(line, body_style))

    document.build(story)

    return file_path
