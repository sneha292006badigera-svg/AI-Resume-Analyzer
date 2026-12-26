
import fitz
from docx import Document
from io import BytesIO


def extract_text_from_pdf(file):
    """Extract text from a PDF resume."""

    try:
        pdf_bytes = file.read()

        text = ""

        pdf_document = fitz.open(
            stream=pdf_bytes,
            filetype="pdf"
        )

        for page in pdf_document:
            text += page.get_text()

        pdf_document.close()

        return text

    except Exception as error:
        raise ValueError(
            "Unable to read the PDF file. "
            "Please upload a valid and uncorrupted PDF."
        ) from error


def extract_text_from_docx(file):
    """Extract text from a DOCX resume."""

    try:
        docx_bytes = file.read()

        document = Document(BytesIO(docx_bytes))

        text = ""

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

        return text

    except Exception as error:
        raise ValueError(
            "Unable to read the DOCX file. "
            "Please upload a valid and uncorrupted DOCX."
        ) from error
