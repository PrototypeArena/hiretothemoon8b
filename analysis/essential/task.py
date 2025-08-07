# ==============================================================
# FILE: analysis/essential/task.py
# DIRECT PROCESSING - USING ANTHROPIC CLAUDE
# ==============================================================
import logging
import base64
from anthropic import Anthropic
from django.utils import timezone
from django.conf import settings
from ..models import AnalysisRequest, AnalysisResult
from .prompt_builder import EssentialPromptBuilder
from .response_handler import EssentialResponseHandler
from .config import ESSENTIAL_CONFIG

logger = logging.getLogger(__name__)


def process_essential_analysis_direct(analysis_request_id):
    """
    DIRECT PROCESSING: Process essential analysis immediately using Claude API.
    NO CELERY - runs synchronously in Django request.

    Args:
        analysis_request_id: UUID of the AnalysisRequest
    
    Returns:
        dict: Analysis result data
    """
    try:
        # Get the analysis request
        analysis_request = AnalysisRequest.objects.get(id=analysis_request_id)
        analysis_result = analysis_request.results.first()

        # Update status to processing
        analysis_request.status = 'processing'
        analysis_request.started_at = timezone.now()
        analysis_request.save(update_fields=['status', 'started_at'])

        analysis_result.status = 'processing'
        analysis_result.started_at = timezone.now()
        analysis_result.save(update_fields=['status', 'started_at'])

        logger.info(f"Starting essential analysis for request {analysis_request_id}")

        # Build the prompt
        prompt_data = EssentialPromptBuilder.build_prompt(
            job_description=analysis_request.job_description,
            perspective=analysis_request.perspective
        )

        # DATABASE-ONLY STORAGE: Get resume binary data from database
        resume_binary_data = analysis_request.get_resume_pdf_bytes()

        if not resume_binary_data:
            raise Exception("Resume binary data not found in database")

        # Initialize Claude client
        client = Anthropic(api_key=settings.ANTHROPIC_API_KEY)

        # Prepare PDF for Claude
        resume_filename = analysis_request.resume_filename or "resume.pdf"
        logger.info(f"Processing resume binary data: {resume_filename} ({analysis_request.resume_file_size} bytes)")
        
        # Convert binary data to base64 for Claude
        resume_base64 = base64.b64encode(resume_binary_data).decode('utf-8')
        
        # Create message content with PDF document and analysis instructions
        message_content = [
            {
                "type": "document",
                "source": {
                    "type": "base64",
                    "media_type": "application/pdf",
                    "data": resume_base64
                }
            },
            {
                "type": "text",
                "text": f"""I am analyzing a resume against a job description for an employer. 

JOB DESCRIPTION:
{analysis_request.job_description}

ANALYSIS INSTRUCTIONS:
{prompt_data['formatted_prompt']}

Please analyze the resume document I've provided above against this job description and provide a comprehensive analysis following the exact JSON format specified in the analysis instructions."""
            }
        ]

        logger.info("Created message with PDF document and analysis instructions")

        # Generate content with Claude API
        logger.info(f"SENDING REQUEST TO CLAUDE API for analysis {analysis_request_id}...")
        
        try:
            response = client.messages.create(
                model=ESSENTIAL_CONFIG['CLAUDE_MODEL'],
                max_tokens=ESSENTIAL_CONFIG['CLAUDE_GENERATION_CONFIG']['max_tokens'],
                temperature=ESSENTIAL_CONFIG['CLAUDE_GENERATION_CONFIG']['temperature'],
                messages=[
                    {
                        "role": "user",
                        "content": message_content
                    }
                ]
            )
            logger.info(f"CLAUDE API RESPONSE RECEIVED for analysis {analysis_request_id}")
            
        except Exception as api_error:
            logger.error(f"CLAUDE API CALL FAILED for analysis {analysis_request_id}: {str(api_error)}")
            raise api_error

        # Process the response using the existing response handler
        result_data = EssentialResponseHandler.process_response(
            response, analysis_request, analysis_result
        )

        logger.info(f"Analysis completed successfully using Claude PDF processing")
        logger.info(f"ANALYSIS COMPLETED SUCCESSFULLY for request {analysis_request_id}")
        logger.info(f"RESULTS SAVED TO DATABASE for analysis {analysis_request_id}")

        return result_data

    except Exception as e:
        logger.error(f"Error processing essential analysis: {str(e)}", exc_info=True)
        
        # Update status to failed
        if 'analysis_request' in locals():
            analysis_request.status = 'failed'
            analysis_request.error_message = str(e)
            analysis_request.completed_at = timezone.now()
            analysis_request.save(update_fields=['status', 'error_message', 'completed_at'])
            
        if 'analysis_result' in locals():
            analysis_result.status = 'failed'
            analysis_result.error_message = str(e)
            analysis_result.completed_at = timezone.now()
            analysis_result.save(update_fields=['status', 'error_message', 'completed_at'])
        
        raise