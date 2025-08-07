import os
import re
import logging
import tempfile  # Add missing import for tempfile
from django.conf import settings
from django.core.files.storage import default_storage
from django.core.files.base import ContentFile

# PDF processing (for page counting only)
try:
    import PyPDF2
    from PyPDF2 import PdfReader
    PYPDF2_AVAILABLE = True
except ImportError:
    PyPDF2 = None
    PYPDF2_AVAILABLE = False
    logging.warning("PyPDF2 is not installed. PDF page counting will not be available.")

# DOCX processing - Check if available
try:
    import docx
    from docx import Document
    DOCX_AVAILABLE = True
except ImportError:
    docx = None
    DOCX_AVAILABLE = False
    logging.warning("python-docx is not installed. DOCX page counting will not be available.")

logger = logging.getLogger(__name__)


def count_pdf_pages(file):

    if not PYPDF2_AVAILABLE:
        logger.warning("PyPDF2 is not available for PDF page counting. Assuming 1 page.")
        return 1
    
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

    if not DOCX_AVAILABLE:
        logger.warning("python-docx is not available for DOCX page counting. Assuming 1 page.")
        return 1
    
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


def save_document_file(file, user_id, document_type):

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

    if not text:
        return 0
    
    # Split by whitespace and count non-empty tokens
    words = [word for word in text.split() if word.strip()]
    return len(words)