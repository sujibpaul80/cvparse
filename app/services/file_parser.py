import pdfplumber
from docx import Document
from docx.oxml.text.paragraph import CT_P
from docx.oxml.table import CT_Tbl
from docx.text.paragraph import Paragraph
from docx.table import Table
from typing import List


# -------------------------------
# Utility: Clean extracted text
# -------------------------------
def clean_text(lines: List[str]) -> str:
    return "\n".join([line.strip() for line in lines if line.strip()])


# -------------------------------
# Detect bullet / list paragraph
# -------------------------------
def is_list_paragraph(para: Paragraph) -> bool:
    return para._p.pPr is not None and para._p.pPr.numPr is not None


# ----------------------------------
# PDF Extraction (Text + Tables)
# ----------------------------------
def extract_text_from_pdf(file_path: str) -> str:
    content: List[str] = []

    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text = page.extract_text()
            if text:
                content.extend(text.splitlines())

            tables = page.extract_tables()
            for table in tables:
                for row in table:
                    row_text = [cell.strip() for cell in row if cell]
                    if row_text:
                        content.append(" | ".join(row_text))

    return clean_text(content)


# ----------------------------------
# DOCX Extraction (HEADING + BULLET SAFE)
# ----------------------------------
def extract_text_from_docx(file_path: str) -> str:
    doc = Document(file_path)
    content: List[str] = []

    for block in doc.element.body:

        # ---------- Paragraph ----------
        if isinstance(block, CT_P):
            para = Paragraph(block, doc)
            text = para.text.strip()

            if not text:
                continue

            style = para.style.name if para.style else ""

            # Headings
            if style.startswith("Heading"):
                level = style.replace("Heading", "").strip()
                content.append(f"\n### HEADING {level}: {text.upper()}")

            # Bullet / Sub-list (FULL LINE PRESERVED)
            elif is_list_paragraph(para):
                normalized = text.replace("\n", " ").strip()
                content.append(f"- {normalized}")

            #  Normal paragraph
            else:
                content.append(text)

        # ---------- Tables ----------
        elif isinstance(block, CT_Tbl):
            table = Table(block, doc)
            for row in table.rows:
                row_text = [cell.text.strip() for cell in row.cells if cell.text.strip()]
                if row_text:
                    content.append(" | ".join(row_text))

    # ---------- Headers & Footers ----------
    for section in doc.sections:
        for para in section.header.paragraphs:
            if para.text.strip():
                content.append(f"HEADER: {para.text.strip()}")

        for para in section.footer.paragraphs:
            if para.text.strip():
                content.append(f"FOOTER: {para.text.strip()}")

    return clean_text(content)


# ----------------------------------
# Unified Extractor
# ----------------------------------
def extract_text(file_path: str, file_type: str) -> str:
    file_type = file_type.lower()

    if file_type == "pdf":
        return extract_text_from_pdf(file_path)

    elif file_type in ("doc", "docx"):
        return extract_text_from_docx(file_path)

    else:
        raise ValueError("Unsupported file format")
