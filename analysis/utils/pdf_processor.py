# ====================================================================
# SHARED PDF PROCESSING UTILITY - PREVENTS FUTURE ISSUES
# ====================================================================

import logging
import base64
from typing import Dict, List, Optional
from django.utils import timezone

from ..models import AnalysisRequest

logger = logging.getLogger(__name__)


class PDFProcessorForClaude:
    """
    Shared utility for processing PDF documents for Claude AI analysis.
    
    This utility ensures consistent PDF handling across all analysis types:
    - Essential Analysis
    - Deep Analysis  
    - Future Analysis Types
    
    Prevents the PDF text extraction issues that caused 400 Bad Request errors.
    """
    
    @staticmethod
    def prepare_pdf_for_claude(analysis_request: AnalysisRequest) -> Dict:
        """
        Prepare PDF resume data for Claude AI processing.
        
        Returns data structure compatible with Claude's document API:
        - Binary PDF data converted to base64
        - Proper metadata for document type
        - Error handling for missing data
        
        Args:
            analysis_request: AnalysisRequest containing PDF binary data
            
        Returns:
            Dict containing base64 PDF data and metadata
            
        Raises:
            Exception: If resume binary data not found
        """
        # Get resume binary data from database
        resume_binary_data = analysis_request.get_resume_pdf_bytes()
        
        if not resume_binary_data:
            raise Exception("Resume binary data not found in database")
        
        # Convert binary data to base64 for Claude
        resume_base64 = base64.b64encode(resume_binary_data).decode('utf-8')
        resume_filename = analysis_request.resume_filename or "resume.pdf"
        
        logger.info(f"PDF prepared for Claude: {resume_filename} ({analysis_request.resume_file_size} bytes)")
        
        return {
            'resume_binary_data': resume_binary_data,
            'resume_base64': resume_base64,
            'resume_filename': resume_filename,
            'resume_file_size': analysis_request.resume_file_size,
            'resume_content_type': analysis_request.resume_content_type
        }
    
    @staticmethod
    def create_claude_document_message(
        pdf_data: Dict, 
        job_description: str, 
        analysis_instructions: str,
        analysis_level: str = 'essential',
        perspective: str = 'employer'
    ) -> List[Dict]:
        """
        Create Claude message content with PDF document structure.
        
        This is the CORRECT way to send PDFs to Claude that both
        essential and deep analysis should use.
        
        Args:
            pdf_data: Output from prepare_pdf_for_claude()
            job_description: Job description text
            analysis_instructions: Analysis prompt template
            analysis_level: 'essential' or 'deep'
            perspective: 'candidate' or 'employer'
            
        Returns:
            List of message content objects for Claude API
        """
        # Create message content with PDF document and analysis instructions
        message_content = [
            {
                "type": "document",
                "source": {
                    "type": "base64",
                    "media_type": "application/pdf",
                    "data": pdf_data['resume_base64']
                }
            },
            {
                "type": "text",
                "text": f"""I am analyzing a resume against a job description for an {perspective}.

JOB DESCRIPTION:
{job_description}

ANALYSIS LEVEL: {analysis_level}
PERSPECTIVE: {perspective}

ANALYSIS INSTRUCTIONS:
{analysis_instructions}

Please analyze the resume document I've provided above against this job description and provide a comprehensive analysis following the exact JSON format specified in the analysis instructions."""
            }
        ]
        
        logger.info(f"Created Claude message with PDF document for {analysis_level} {perspective} analysis")
        return message_content
    
    @staticmethod
    def validate_pdf_data(analysis_request: AnalysisRequest) -> bool:
        """
        Validate that analysis request has valid PDF data.
        
        Args:
            analysis_request: AnalysisRequest to validate
            
        Returns:
            bool: True if PDF data is valid, False otherwise
        """
        if not analysis_request.resume_pdf_data:
            logger.error(f"Analysis request {analysis_request.id} missing PDF binary data")
            return False
            
        if not analysis_request.resume_filename:
            logger.warning(f"Analysis request {analysis_request.id} missing filename")
            
        if not analysis_request.resume_file_size:
            logger.warning(f"Analysis request {analysis_request.id} missing file size")
            
        return True


class PDFProcessingError(Exception):
    """Custom exception for PDF processing errors."""
    pass