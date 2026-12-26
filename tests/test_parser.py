
import unittest
from io import BytesIO

import fitz
from docx import Document

from modules.resume_parser import (
    extract_text_from_pdf,
    extract_text_from_docx
)


class TestResumeParser(unittest.TestCase):

    def create_pdf(self):
        """Create a sample PDF in memory."""

        pdf = fitz.open()

        page = pdf.new_page()

        page.insert_text(
            (50, 50),
            "Python Java SQL Resume"
        )

        pdf_bytes = pdf.tobytes()

        pdf.close()

        return BytesIO(pdf_bytes)

    def create_docx(self):
        """Create a sample DOCX in memory."""

        document = Document()

        document.add_paragraph(
            "Python Java SQL Resume"
        )

        file_bytes = BytesIO()

        document.save(file_bytes)

        file_bytes.seek(0)

        return file_bytes

    def test_extract_text_from_pdf(self):
        """Test successful PDF text extraction."""

        pdf_file = self.create_pdf()

        extracted_text = extract_text_from_pdf(pdf_file)

        self.assertIn("Python", extracted_text)
        self.assertIn("Java", extracted_text)
        self.assertIn("SQL", extracted_text)

    def test_extract_text_from_docx(self):
        """Test successful DOCX text extraction."""

        docx_file = self.create_docx()

        extracted_text = extract_text_from_docx(docx_file)

        self.assertIn("Python", extracted_text)
        self.assertIn("Java", extracted_text)
        self.assertIn("SQL", extracted_text)

    def test_invalid_pdf(self):
        """Test rejection of a corrupted PDF."""

        invalid_file = BytesIO(b"This is not a valid PDF")

        with self.assertRaises(ValueError):
            extract_text_from_pdf(invalid_file)

    def test_invalid_docx(self):
        """Test rejection of a corrupted DOCX."""

        invalid_file = BytesIO(b"This is not a valid DOCX")

        with self.assertRaises(ValueError):
            extract_text_from_docx(invalid_file)


if __name__ == "__main__":
    unittest.main()
