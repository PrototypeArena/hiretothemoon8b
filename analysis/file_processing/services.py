import logging
from django.core.exceptions import ValidationError
from django.utils import timezone

from analysis.models import AnalysisRequest
from .validators import (
    validate_resume_file_type,
    validate_resume_file_size,
    validate_resume_page_count,
    validate_job_description_length
)
from .extractors import (
    extract_document_text,
    normalize_text,
    count_words
)

logger = logging.getLogger(__name__)


class DocumentProcessingError(Exception):
     pass


def process_resume_file_database_storage(uploaded_file, analysis_request):
    """
    DATABASE-ONLY STORAGE: Process resume file and store binary data directly in AnalysisRequest
    CRITICAL: No local files - all data stored as BYTEA in PostgreSQL
    """
    try:
        # Validate file
        validate_resume_file_type(uploaded_file)
        validate_resume_file_size(uploaded_file)
        page_count = validate_resume_page_count(uploaded_file)
        
        # Store resume as binary data in database
        analysis_request.save_resume_from_upload(uploaded_file)
        
        # Optional: Extract text from PDF for resume_text field (placeholder for now)
        placeholder_text = "[PDF document - text not extracted]"
        analysis_request.resume_text = placeholder_text
        
        logger.info(f"Resume stored in database: {uploaded_file.name} ({analysis_request.resume_file_size} bytes)")
        
        return True, placeholder_text
    
    except ValidationError as e:
        logger.warning(f"Resume validation error: {str(e)}")
        raise DocumentProcessingError(f"Resume validation failed: {str(e)}")
    
    except Exception as e:
        logger.error(f"Error processing resume: {str(e)}", exc_info=True)
        raise DocumentProcessingError(f"Resume processing failed: {str(e)}")


def process_job_description_database_storage(text, analysis_request):
    """
    DATABASE-ONLY STORAGE: Process job description and store directly in AnalysisRequest
    CRITICAL: No separate Document model - text stored in analysis_request.job_description
    """
    try:
        # Validate text length
        validate_job_description_length(text)
        
        # Normalize text
        normalized_text = normalize_text(text)
        
        # Calculate statistics
        word_count = count_words(normalized_text)
        
        # Store job description directly in AnalysisRequest
        analysis_request.job_description = normalized_text
        
        logger.info(f"Job description stored in database: {word_count} words, {len(normalized_text)} characters")
        
        return True, normalized_text
    
    except ValidationError as e:
        logger.warning(f"Job description validation error: {str(e)}")
        raise DocumentProcessingError(f"Job description validation failed: {str(e)}")
    
    except Exception as e:
        logger.error(f"Error processing job description: {str(e)}", exc_info=True)
        raise DocumentProcessingError(f"Job description processing failed: {str(e)}")


def get_analysis_history(user, limit=10):
    """
    DATABASE-ONLY STORAGE: Get user's analysis history from AnalysisRequest
    CRITICAL: No more Document model - use AnalysisRequest for history
    """
    return AnalysisRequest.objects.filter(user=user).order_by('-created_at')[:limit]


def delete_analysis_request(request_id, user):
    """
    DATABASE-ONLY STORAGE: Delete an analysis request and all its binary data
    CRITICAL: No file deletion needed - all data in database
    """
    try:
        analysis_request = AnalysisRequest.objects.get(id=request_id)
        
        # Check ownership
        if analysis_request.user != user:
            raise DocumentProcessingError("You don't have permission to delete this analysis")
        
        # Delete the analysis request (binary data is automatically deleted)
        analysis_request.delete()
        
        logger.info(f"Analysis request deleted: {request_id}")
        return True
    
    except AnalysisRequest.DoesNotExist:
        raise DocumentProcessingError("Analysis request not found")
    
    except Exception as e:
        logger.error(f"Error deleting analysis request: {str(e)}")
        raise DocumentProcessingError(f"Failed to delete analysis request: {str(e)}")