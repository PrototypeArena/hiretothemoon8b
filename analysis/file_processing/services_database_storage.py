# ====================================================================
# FILE: analysis/file_processing/services_database_storage.py
# ULTRA THINKING: DATABASE-ONLY FILE PROCESSING
# CRITICAL: NO LOCAL FILES - ALL BINARY DATA IN AWS RDS POSTGRESQL
# ====================================================================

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

logger = logging.getLogger(__name__)


class DocumentProcessingError(Exception):
    """Exception raised when document processing fails"""
    pass


def process_resume_file_database_storage(file, user, save_for_future=False, title=None):
    """
    ULTRA THINKING: Process resume file with DATABASE-ONLY storage
    CRITICAL: Store binary data in PostgreSQL BYTEA, no filesystem
    
    Args:
        file: UploadedFile object
        user: User instance
        save_for_future: Whether to save document for future use
        title: Optional document title
    
    Returns:
        Document instance with binary data stored in database
    """
    try:
        # Validate file - same validation logic
        validate_resume_file_type(file)
        validate_resume_file_size(file)
        page_count = validate_resume_page_count(file)
        
        # ULTRA THINKING: Read file as binary data instead of saving to disk
        file.seek(0)  # Reset file pointer to beginning
        file_binary_data = file.read()
        
        # Extract metadata
        filename = file.name
        file_size = len(file_binary_data)
        content_type = file.content_type or 'application/pdf'
        
        # Create placeholder text (no text extraction for essential analysis)
        placeholder_text = f"[PDF document - {filename} - {file_size} bytes]"
        
        # CRITICAL: Store everything in database, no filesystem
        with transaction.atomic():
            document = Document.objects.create(
                user=user,
                title=title or filename,
                document_type='resume',
                content=placeholder_text,
                # DATABASE-ONLY STORAGE:
                file_data=file_binary_data,  # BYTEA in PostgreSQL
                file_name=filename,
                file_size=file_size,
                content_type=content_type,
                page_count=page_count,
                word_count=0,  # No text extraction
                is_saved=save_for_future,
                metadata={
                    'processing_method': 'database_storage',
                    'original_filename': filename,
                    'upload_timestamp': timezone.now().isoformat(),
                }
            )
        
        logger.info(f"Processed resume file with database storage: {filename} ({file_size} bytes)")
        return document
        
    except ValidationError as e:
        logger.error(f"Resume validation failed: {e}")
        raise DocumentProcessingError(f"Resume validation failed: {e}")
    except Exception as e:
        logger.error(f"Resume processing failed: {e}")
        raise DocumentProcessingError(f"Resume processing failed: {e}")


def process_job_description_database_storage(text_content, user, title=None):
    """
    ULTRA THINKING: Process job description with database storage
    Job descriptions are text-only, stored in database TEXT field
    
    Args:
        text_content: Job description text
        user: User instance
        title: Optional document title
    
    Returns:
        Document instance with text stored in database
    """
    try:
        # Validate job description
        validate_job_description_length(text_content)
        
        # Count words
        word_count = len(text_content.split())
        
        # Store in database (TEXT field, not binary)
        with transaction.atomic():
            document = Document.objects.create(
                user=user,
                title=title or f"Job Description - {word_count} words",
                document_type='job_description',
                content=text_content,
                # No binary data for text-only documents
                file_data=None,
                file_name=None,
                file_size=len(text_content.encode('utf-8')),  # Text size in bytes
                content_type='text/plain',
                word_count=word_count,
                page_count=1,
                metadata={
                    'processing_method': 'database_text_storage',
                    'character_count': len(text_content),
                    'upload_timestamp': timezone.now().isoformat(),
                }
            )
        
        logger.info(f"Processed job description: {word_count} words")
        return document
        
    except ValidationError as e:
        logger.error(f"Job description validation failed: {e}")
        raise DocumentProcessingError(f"Job description validation failed: {e}")
    except Exception as e:
        logger.error(f"Job description processing failed: {e}")
        raise DocumentProcessingError(f"Job description processing failed: {e}")


def get_saved_documents_database_storage(user, document_type=None):
    """
    ULTRA THINKING: Get saved documents from database
    All documents stored in database, no filesystem access
    
    Args:
        user: User instance
        document_type: Optional filter by document type
    
    Returns:
        QuerySet of Document instances
    """
    queryset = Document.objects.filter(
        user=user,
        is_saved=True
    ).order_by('-created_at')
    
    if document_type:
        queryset = queryset.filter(document_type=document_type)
    
    return queryset


def get_document_binary_data(document):
    """
    ULTRA THINKING: Get binary data from database storage
    CRITICAL: Returns bytes directly from PostgreSQL BYTEA
    
    Args:
        document: Document instance
    
    Returns:
        bytes: Binary file data from database
    """
    if not document.has_file_data:
        raise DocumentProcessingError("Document has no binary data")
    
    return document.file_data


def create_resume_download_response(document):
    """
    ULTRA THINKING: Create HTTP response for resume download
    Serves binary data from database instead of file
    
    Args:
        document: Document instance with binary data
    
    Returns:
        HttpResponse with PDF binary data
    """
    from django.http import HttpResponse
    
    if not document.has_file_data:
        raise DocumentProcessingError("Document has no binary data to download")
    
    response = HttpResponse(
        document.file_data,
        content_type=document.content_type or 'application/pdf'
    )
    
    # Set download filename
    filename = document.file_name or f"document_{document.id}.pdf"
    response['Content-Disposition'] = f'attachment; filename="{filename}"'
    response['Content-Length'] = str(document.file_size)
    
    return response


def delete_document_database_storage(document_id, user):
    """
    ULTRA THINKING: Delete document from database
    Only database deletion needed - no filesystem cleanup
    
    Args:
        document_id: Document UUID
        user: User instance (for permission check)
    
    Returns:
        bool: True if deleted, False if not found
    """
    try:
        document = Document.objects.get(id=document_id, user=user)
        document.delete()
        logger.info(f"Deleted document from database: {document_id}")
        return True
    except Document.DoesNotExist:
        logger.warning(f"Document not found for deletion: {document_id}")
        return False
    except Exception as e:
        logger.error(f"Error deleting document {document_id}: {e}")
        raise DocumentProcessingError(f"Error deleting document: {e}")


def get_storage_statistics(user=None):
    """
    ULTRA THINKING: Get storage statistics from database
    Calculate total binary data size in PostgreSQL
    
    Args:
        user: Optional user filter
    
    Returns:
        dict: Storage statistics
    """
    from django.db.models import Sum, Count
    
    queryset = Document.objects.all()
    if user:
        queryset = queryset.filter(user=user)
    
    stats = queryset.aggregate(
        total_documents=Count('id'),
        total_size_bytes=Sum('file_size'),
        resume_count=Count('id', filter=models.Q(document_type='resume')),
        job_description_count=Count('id', filter=models.Q(document_type='job_description')),
    )
    
    # Convert to MB
    total_size_mb = 0
    if stats['total_size_bytes']:
        total_size_mb = round(stats['total_size_bytes'] / (1024 * 1024), 2)
    
    return {
        'total_documents': stats['total_documents'] or 0,
        'total_size_bytes': stats['total_size_bytes'] or 0,
        'total_size_mb': total_size_mb,
        'resume_count': stats['resume_count'] or 0,
        'job_description_count': stats['job_description_count'] or 0,
        'storage_type': 'database_only',
        'storage_location': 'AWS RDS PostgreSQL BYTEA',
    }