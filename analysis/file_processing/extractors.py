import os
import re
import logging
from django.conf import settings
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile

# PDF processing (for page counting only)
try:
    import PyPDF2
    from PyPDF2 import PdfReader
except ImportError:
    PyPDF2 = None

# DOCX processing - Commented out as no longer needed
# try:
#     import docx
#     from docx import Document
# except ImportError:
#     docx = None

# Image processing for OCR - Commented out as no longer needed
# try:
#     import pytesseract
#     from pdf2image import convert_from_bytes
#     from PIL import Image
# except ImportError:
#     pytesseract = None

logger = logging.getLogger(__name__)


def count_pdf_pages(file):
    """
    Count the number of pages in a PDF file.
    
    Args:
        file: A file-like object containing a PDF
        
    Returns:
        int: The number of pages in the PDF
    
    Raises:
        Exception: If there is an error reading the PDF
    """
    if PyPDF2 is None:
        raise ImportError("PyPDF2 is required for PDF processing.")
    
    try:
        # Reset file pointer to beginning
        file.seek(0)
        
        # Open the PDF file
        pdf = PdfReader(file)
        
        # Get the number of pages
        page_count = len(pdf.pages)
        
        # Reset file pointer to beginning
        file.seek(0)
        
        return page_count
    except Exception as e:
        logger.error(f"Error counting PDF pages: {str(e)}")
        raise


def count_docx_pages(file):
    """
    Estimate the number of pages in a DOCX file.
    Note: This is an approximation as the exact page count depends on
    the rendering engine.
    
    Args:
        file: A file-like object containing a DOCX document
        
    Returns:
        int: Estimated number of pages in the document
    
    Raises:
        Exception: If there is an error reading the document
    """
    if docx is None:
        raise ImportError("python-docx is required for DOCX processing.")
    
    try:
        # Reset file pointer to beginning
        file.seek(0)
        
        # Create a temporary file to save the DOCX
        with tempfile.NamedTemporaryFile(delete=False, suffix='.docx') as temp_file:
            temp_file.write(file.read())
            temp_path = temp_file.name
        
        try:
            # Open the document
            doc = Document(temp_path)
            
            # Estimate page count based on paragraphs (rough approximation)
            # A typical page has around 250-300 words or 5-7 paragraphs
            paragraphs = len(doc.paragraphs)
            tables = len(doc.tables)
            
            # Rough heuristic: assume 6 paragraphs per page
            paragraphs_per_page = 6
            estimated_pages = max(1, (paragraphs + tables * 2) // paragraphs_per_page)
            
            # Reset file pointer to beginning
            file.seek(0)
            
            return estimated_pages
        finally:
            # Clean up temporary file
            if os.path.exists(temp_path):
                os.unlink(temp_path)
    except Exception as e:
        logger.error(f"Error counting DOCX pages: {str(e)}")
        raise


# PDF text extraction functions have been removed
# The system now only counts pages and passes the PDF directly to Gemini API

# def extract_text_from_pdf(file):
#     """
#     REMOVED: Text extraction is no longer performed.
#     PDF files are now sent directly to Gemini API.
#     """
#     pass


# def extract_text_from_pdf_ocr(file):
#     """
#     REMOVED: OCR functionality is no longer used.
#     PDF files are now sent directly to Gemini API.
#     """
#     pass


# DOCX processing functions have been removed
# The system now only supports PDF files

# def extract_text_from_docx(file):
#     """
#     REMOVED: DOCX processing is no longer supported.
#     The system only accepts PDF files now.
#     """
#     pass


# def extract_text_from_doc(file):
#     """
#     REMOVED: DOC processing is no longer supported.
#     The system only accepts PDF files now.
#     """
#     pass


def save_document_file(file, user_id, document_type):
    """
    Save an uploaded document file to the storage backend.
    
    Args:
        file: The uploaded file object
        user_id: ID of the user who uploaded the file
        document_type: Type of document ('resume' or 'job_description')
        
    Returns:
        tuple: (file_path, file_url)
            - file_path: Path where the file is stored
            - file_url: URL to access the file
    """
    if not file:
        return None, None
    
    # Generate a unique filename
    filename = file.name
    _, ext = os.path.splitext(filename)
    safe_filename = f"{document_type}_{user_id}_{os.urandom(8).hex()}{ext}"
    
    # Generate path with year/month/day structure
    from datetime import datetime
    date_path = datetime.now().strftime('%Y/%m/%d')
    
    # Save file to storage
    file_path = f"{document_type}s/{date_path}/{safe_filename}"
    
    # Save the file
    file.seek(0)
    path = default_storage.save(file_path, ContentFile(file.read()))
    file.seek(0)
    
    # Get URL
    file_url = default_storage.url(path)
    
    return path, file_url


def extract_document_text(file):
    """
    THIS FUNCTION IS NO LONGER USED FOR RESUME PROCESSING
    Text extraction is now skipped for PDFs which are sent directly to Gemini API.
    
    This function is kept only for compatibility reasons but should not be called
    for resume processing.
    
    Args:
        file: The document file object
        
    Returns:
        tuple: (placeholder_text, metadata)
            - placeholder_text: A simple placeholder string
            - metadata: Dictionary with minimal info
    
    Raises:
        ValueError: If the file type is not PDF
    """
    if not file:
        return "", {}
    
    # Get file extension
    _, ext = os.path.splitext(file.name.lower())
    
    # Now only PDF files are supported
    if ext == '.pdf':
        # Count pages only
        page_count = count_pdf_pages(file)
        
        return "[PDF document - text not extracted]", {
            "page_count": page_count,
            "extraction_method": "none"
        }
    else:
        raise ValueError(f"Unsupported file type: {ext}. Only PDF files are accepted.")


def normalize_text(text):
    """
    Normalize text to improve processing quality.
    
    Args:
        text: Raw extracted text
        
    Returns:
        str: Normalized text
    """
    if not text:
        return ""
    
    # Replace multiple spaces with a single space
    text = re.sub(r'\s+', ' ', text)
    
    # Replace multiple newlines with a single newline
    text = re.sub(r'\n+', '\n', text)
    
    # Strip leading/trailing whitespace from each line
    text = '\n'.join(line.strip() for line in text.split('\n'))
    
    # Remove control characters
    text = re.sub(r'[\x00-\x1F\x7F]', '', text)
    
    # Remove extremely long words (likely parsing artifacts)
    text = re.sub(r'\S{50,}', '', text)
    
    return text.strip()


def count_words(text):
    """
    Count the number of words in a text.
    
    Args:
        text: The text to count words in
        
    Returns:
        int: Number of words
    """
    if not text:
        return 0
    
    # Split by whitespace and count non-empty tokens
    words = [word for word in text.split() if word.strip()]
    return len(words)