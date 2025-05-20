import os
import logging
from django.core.exceptions import ValidationError
from django.db import transaction
from django.utils import timezone
from django.conf import settings

from analysis.models import Document
from .validators import (
    validate_resume_file_type,
    validate_resume_file_size,
    validate_resume_page_count,
    validate_job_description_length
)
from .extractors import (
    extract_document_text,
    normalize_text,
    count_words,
    save_document_file
)

logger = logging.getLogger(__name__)


class DocumentProcessingError(Exception):
    """Exception raised for errors in the document processing pipeline."""
    pass


def process_resume_file(file, user, save_for_future=False, title=None):
    """
    Process an uploaded resume file, checking it's a valid PDF and saving it.
    No text extraction is performed - the PDF file is used directly for analysis.
    
    Args:
        file: The uploaded PDF file object
        user: User who uploaded the file
        save_for_future: Whether to save the document for future use
        title: Optional title for the document (defaults to filename)
        
    Returns:
        tuple: (document, placeholder_text)
            - document: Document model instance
            - placeholder_text: Empty string or placeholder text
            
    Raises:
        DocumentProcessingError: If there's an error during processing
    """
    try:
        # Validate file
        validate_resume_file_type(file)
        validate_resume_file_size(file)
        page_count = validate_resume_page_count(file)
        
        # Create placeholder text (no text extraction)
        placeholder_text = "[PDF document - text not extracted]"
        
        # Always save the file to maintain access to the original PDF
        file_path, file_url = save_document_file(file, user.id, 'resume')
        
        # Create document record
        with transaction.atomic():
            document = Document.objects.create(
                user=user,
                title=title or file.name,
                document_type='resume',
                content=placeholder_text,
                file=file_path,
                file_name=file.name,
                file_size=file.size,
                content_type=file.content_type,
                word_count=0,
                page_count=page_count,
                metadata={
                    'page_count': page_count,
                    'file_size': file.size,
                    'extraction_method': 'none'
                },
                is_saved=save_for_future
            )
        
        return document, placeholder_text
    
    except ValidationError as e:
        logger.warning(f"Resume validation error: {str(e)}")
        raise DocumentProcessingError(f"Resume validation failed: {str(e)}")
    
    except Exception as e:
        logger.error(f"Error processing resume: {str(e)}", exc_info=True)
        raise DocumentProcessingError(f"Resume processing failed: {str(e)}")


def process_job_description(text, user, save_for_future=False, title=None):
    """
    Process a job description, validating and normalizing the text.
    
    Args:
        text: Job description text
        user: User who submitted the job description
        save_for_future: Whether to save the document for future use
        title: Optional title for the document
        
    Returns:
        tuple: (document, normalized_text)
            - document: Document model instance
            - normalized_text: Normalized text content
            
    Raises:
        DocumentProcessingError: If there's an error during processing
    """
    try:
        # Validate text length
        validate_job_description_length(text)
        
        # Normalize text
        normalized_text = normalize_text(text)
        
        # Calculate statistics
        word_count = count_words(normalized_text)
        
        # Create document record
        with transaction.atomic():
            document = Document.objects.create(
                user=user,
                title=title or f"Job Description {timezone.now().strftime('%Y-%m-%d %H:%M')}",
                document_type='job_description',
                content=normalized_text,
                word_count=word_count,
                metadata={
                    'char_count': len(normalized_text),
                    'word_count': word_count
                },
                is_saved=save_for_future
            )
        
        return document, normalized_text
    
    except ValidationError as e:
        logger.warning(f"Job description validation error: {str(e)}")
        raise DocumentProcessingError(f"Job description validation failed: {str(e)}")
    
    except Exception as e:
        logger.error(f"Error processing job description: {str(e)}", exc_info=True)
        raise DocumentProcessingError(f"Job description processing failed: {str(e)}")


def get_saved_documents(user, document_type=None, limit=10):
    """
    Get saved documents for a user.
    
    Args:
        user: User to get documents for
        document_type: Optional filter by document type
        limit: Maximum number of documents to return
        
    Returns:
        QuerySet: Document objects
    """
    query = Document.objects.filter(user=user, is_saved=True)
    
    if document_type:
        query = query.filter(document_type=document_type)
    
    return query.order_by('-created_at')[:limit]


def delete_document(document_id, user):
    """
    Delete a document.
    
    Args:
        document_id: ID of the document to delete
        user: User requesting the deletion
        
    Returns:
        bool: True if deletion was successful
        
    Raises:
        DocumentProcessingError: If document doesn't exist or user doesn't have permission
    """
    try:
        document = Document.objects.get(id=document_id)
        
        # Check ownership
        if document.user != user:
            raise DocumentProcessingError("You don't have permission to delete this document")
        
        # Delete the file if it exists
        if document.file:
            try:
                document.file.delete()
            except Exception as e:
                logger.error(f"Error deleting file: {str(e)}")
        
        # Delete the document
        document.delete()
        
        return True
    
    except Document.DoesNotExist:
        raise DocumentProcessingError("Document not found")
    
    except Exception as e:
        logger.error(f"Error deleting document: {str(e)}")
        raise DocumentProcessingError(f"Failed to delete document: {str(e)}")