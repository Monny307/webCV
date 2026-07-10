"""
Resume Parser Module
====================
Extracts text from PDF, DOCX, and TXT files.
"""

import io
from typing import Optional
from pdfminer.high_level import extract_text as extract_pdf_text
from pdfminer.pdfparser import PDFSyntaxError
from docx import Document


def extract_text_from_pdf(file_bytes: bytes) -> str:
    """
    Extract text from a PDF file.
    
    Args:
        file_bytes: Raw bytes of the PDF file
        
    Returns:
        Extracted text as string
    """
    try:
        text = extract_pdf_text(io.BytesIO(file_bytes))
        return text.strip()
    except PDFSyntaxError as e:
        raise ValueError(f"Invalid PDF file: {str(e)}")
    except Exception as e:
        raise ValueError(f"Failed to parse PDF: {str(e)}")


def extract_text_from_docx(file_bytes: bytes) -> str:
    """
    Extract text from a DOCX file.
    
    Args:
        file_bytes: Raw bytes of the DOCX file
        
    Returns:
        Extracted text as string
    """
    try:
        doc = Document(io.BytesIO(file_bytes))
        paragraphs = [paragraph.text for paragraph in doc.paragraphs]
        return "\n".join(paragraphs).strip()
    except Exception as e:
        raise ValueError(f"Failed to parse DOCX: {str(e)}")


def extract_text_from_txt(file_bytes: bytes) -> str:
    """
    Extract text from a TXT file.
    
    Args:
        file_bytes: Raw bytes of the TXT file
        
    Returns:
        Extracted text as string
    """
    try:
        # Try UTF-8 first, then fall back to latin-1
        try:
            return file_bytes.decode('utf-8').strip()
        except UnicodeDecodeError:
            return file_bytes.decode('latin-1').strip()
    except Exception as e:
        raise ValueError(f"Failed to parse TXT: {str(e)}")


def extract_text(file_bytes: bytes, filename: str) -> str:
    """
    Extract text from a resume file based on its extension.
    
    Args:
        file_bytes: Raw bytes of the file
        filename: Original filename (used to detect file type)
        
    Returns:
        Extracted text as string
        
    Raises:
        ValueError: If file type is unsupported or parsing fails
    """
    filename_lower = filename.lower()
    
    if filename_lower.endswith('.pdf'):
        return extract_text_from_pdf(file_bytes)
    elif filename_lower.endswith('.docx'):
        return extract_text_from_docx(file_bytes)
    elif filename_lower.endswith('.txt'):
        return extract_text_from_txt(file_bytes)
    else:
        raise ValueError(f"Unsupported file type. Supported: PDF, DOCX, TXT")
