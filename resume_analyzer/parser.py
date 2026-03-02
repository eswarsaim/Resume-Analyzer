"""
parser.py — PDF Resume Text Extraction Module
==============================================
Uses pdfminer.six to extract raw text from uploaded PDF resumes.
Supports both file-path and in-memory BytesIO extraction so we
never need to write temporary files to disk.
"""

import io
from pdfminer.high_level import extract_text


def extract_text_from_pdf(pdf_source) -> str:
    """Extract text content from a PDF file.

    Args:
        pdf_source: Either a file path (str) or a file-like / BytesIO object.

    Returns:
        A string containing the extracted text.
        Returns an empty string if extraction fails.
    """
    try:
        # If the source is a string, treat it as a file path
        if isinstance(pdf_source, str):
            text = extract_text(pdf_source)
        else:
            # Otherwise treat it as a file-like object (BytesIO from Streamlit)
            text = extract_text(pdf_source)
        return text.strip() if text else ""
    except Exception:
        # Gracefully handle any extraction errors
        return ""


def extract_text_from_bytes(pdf_bytes: bytes) -> str:
    """Extract text from raw PDF bytes.

    This is a convenience wrapper that converts bytes into a
    BytesIO stream and then delegates to extract_text_from_pdf.

    Args:
        pdf_bytes: Raw bytes of the PDF file.

    Returns:
        Extracted text as a string, or empty string on failure.
    """
    try:
        stream = io.BytesIO(pdf_bytes)
        return extract_text_from_pdf(stream)
    except Exception:
        return ""
