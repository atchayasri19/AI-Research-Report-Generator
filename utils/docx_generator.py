from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
import os


def generate_docx(report_text, filename="research_report.docx"):

    output_folder = "outputs"
    os.makedirs(output_folder, exist_ok=True)

    file_path = os.path.join(output_folder, filename)

    document = Document()

    # Set page margins
    section = document.sections[0]
    section.top_margin = Inches(0.7)
    section.bottom_margin = Inches(0.7)
    section.left_margin = Inches(0.8)
    section.right_margin = Inches(0.8)

    for line in report_text.split("\n"):

        line = line.strip()

        if not line:
            continue

        if line.startswith("# "):
            heading = document.add_heading(line[2:], level=0)
            heading.alignment = WD_ALIGN_PARAGRAPH.CENTER

        elif line.startswith("## "):
            document.add_heading(line[3:], level=1)

        elif line.startswith("### "):
            document.add_heading(line[4:], level=2)

        else:
            paragraph = document.add_paragraph(line)
            paragraph.paragraph_format.space_after = Pt(8)

    document.save(file_path)

    return file_path