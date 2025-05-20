import os
import magic
import logging
from django.conf import settings
from django.core.exceptions import ValidationError
from django.utils.translation import gettext_lazy as _
from django.template.defaultfilters import filesizeformat

from .extractors import count_pdf_pages, count_docx_pages

logger = logging.getLogger(__name__)

# Define constants with settings fallbacks
MAX_RESUME_SIZE = getattr(settings, 'ANALYSIS_SETTINGS', {}).get('MAX_RESUME_SIZE_MB', 30) * 1024 * 1024
MAX_RESUME_PAGES = getattr(settings, 'ANALYSIS_SETTINGS', {}).get('MAX_RESUME_PAGES', 5)
MIN_JD_LENGTH = getattr(settings, 'ANALYSIS_SETTINGS', {}).get('MIN_JD_LENGTH', 1000)
MAX_JD_LENGTH = getattr(settings, 'ANALYSIS_SETTINGS', {}).get('MAX_JD_LENGTH', 10000)
SUPPORTED_RESUME_FORMATS = getattr(settings, 'ANALYSIS_SETTINGS', {}).get('SUPPORTED_RESUME_FORMATS', [
    'application/pdf'
])


def validate_resume_file_type(file):
    """
    Validates that the uploaded file is a PDF file.
    
    Args:
        file: The uploaded file object
        
    Raises:
        ValidationError: If the file type is not PDF
    """
    if not file:
        raise ValidationError(_('No file was submitted.'))
    
    # Read the first 2048 bytes to determine the file type
    file_header = file.read(2048)
    file.seek(0)  # Reset file pointer
    
    # Use python-magic to determine file type
    mime_type = magic.from_buffer(file_header, mime=True)
    
    if mime_type not in SUPPORTED_RESUME_FORMATS:
        raise ValidationError(
            _('Unsupported file format. Please upload only PDF files. '
              f'Detected format: {mime_type}')
        )
    
    # Validate file extension for PDF
    if mime_type == 'application/pdf' and not file.name.lower().endswith('.pdf'):
        raise ValidationError(_('File extension does not match actual file type. Expected PDF.'))


def validate_resume_file_size(file):
    """
    Validates that the uploaded file doesn't exceed the maximum allowed size.
    
    Args:
        file: The uploaded file object
        
    Raises:
        ValidationError: If the file size exceeds the maximum allowed size
    """
    if not file:
        raise ValidationError(_('No file was submitted.'))
    
    if file.size > MAX_RESUME_SIZE:
        raise ValidationError(
            _('Resume file too large. Maximum size allowed is %(max_size)s. '
              'Uploaded file size is %(current_size)s.') % {
                'max_size': filesizeformat(MAX_RESUME_SIZE),
                'current_size': filesizeformat(file.size)
            }
        )


def validate_resume_page_count(file):
    """
    Validates that the uploaded resume doesn't exceed the maximum allowed number of pages.
    
    Args:
        file: The uploaded file object
        
    Raises:
        ValidationError: If the page count exceeds the maximum allowed
    """
    if not file:
        raise ValidationError(_('No file was submitted.'))
    
    # Get file extension to determine how to count pages
    _, ext = os.path.splitext(file.name.lower())
    
    try:
        if ext == '.pdf':
            page_count = count_pdf_pages(file)
        elif ext in ['.doc', '.docx']:
            page_count = count_docx_pages(file)
        else:
            # If we can't determine page count, assume it's valid
            logger.warning(f"Cannot determine page count for file type: {ext}")
            return
        
        if page_count > MAX_RESUME_PAGES:
            raise ValidationError(
                _('Resume has too many pages. Maximum allowed is %(max_pages)s pages. '
                  'Uploaded resume has %(current_pages)s pages.') % {
                    'max_pages': MAX_RESUME_PAGES,
                    'current_pages': page_count
                }
            )
            
        # Return the page count for metadata
        return page_count
        
    except Exception as e:
        logger.error(f"Error counting pages in resume: {str(e)}")
        raise ValidationError(_('Could not validate resume page count. Please check the file and try again.'))


def validate_job_description_length(text):
    """
    Validates that the job description meets the length requirements.
    
    Args:
        text: The job description text
        
    Raises:
        ValidationError: If the text length is outside the allowed range
    """
    if not text:
        raise ValidationError(_('No job description was provided.'))
    
    text_length = len(text)
    
    if text_length < MIN_JD_LENGTH:
        raise ValidationError(
            _('Job description is too short. Minimum length is %(min_length)s characters. '
              'Current length is %(current_length)s characters.') % {
                'min_length': MIN_JD_LENGTH,
                'current_length': text_length
            }
        )
    
    if text_length > MAX_JD_LENGTH:
        raise ValidationError(
            _('Job description is too long. Maximum length is %(max_length)s characters. '
              'Current length is %(current_length)s characters.') % {
                'max_length': MAX_JD_LENGTH,
                'current_length': text_length
            }
        )
    
    return text_length


def validate_resume_content(text):
    """
    Validates that the extracted resume text contains meaningful content.
    
    Args:
        text: The extracted resume text
        
    Raises:
        ValidationError: If the text appears invalid or empty
    """
    if not text or len(text.strip()) < 100:
        raise ValidationError(
            _('The resume appears to be empty or contains very little text. '
              'Please ensure the document contains extractable text content.')
        )
    
    # Detect potential OCR issues or non-text content
    if len(text.strip()) < 500 and not any(keyword in text.lower() for keyword in 
                                           ['experience', 'education', 'skill', 'work', 'job']):
        raise ValidationError(
            _('The resume may not contain valid text content. '
              'Please ensure the document is not scanned or contains extractable text.')
        )