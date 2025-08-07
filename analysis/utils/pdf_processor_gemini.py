# ====================================================================
# GEMINI PDF PROCESSING UTILITY - FIXES API FORMAT ISSUES
# ====================================================================

import logging
import base64
from typing import Dict, List, Optional
from django.utils import timezone

from ..models import AnalysisRequest

logger = logging.getLogger(__name__)


class PDFProcessorForGemini:
    """
    Utility for processing PDF documents for Gemini API analysis.
    
    This utility ensures correct PDF handling for Gemini's inline_data format:
    - Converts PDF to base64 with proper structure
    - Handles Gemini's specific multipart format
    - Prevents 400 Bad Request errors
    """
    
    @staticmethod
    def prepare_pdf_for_gemini(analysis_request: AnalysisRequest) -> Dict:
        """
        Prepare PDF resume data for Gemini API processing.
        
        Returns data structure compatible with Gemini's inline_data format.
        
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
        
        # Convert binary data to base64 for Gemini (no newlines for API compatibility)
        resume_base64 = base64.b64encode(resume_binary_data).decode('utf-8').replace('\n', '')
        resume_filename = analysis_request.resume_filename or "resume.pdf"
        
        logger.info(f"PDF prepared for Gemini: {resume_filename} ({analysis_request.resume_file_size} bytes)")
        
        return {
            'resume_binary_data': resume_binary_data,
            'resume_base64': resume_base64,
            'resume_filename': resume_filename,
            'resume_file_size': analysis_request.resume_file_size,
            'resume_content_type': analysis_request.resume_content_type or 'application/pdf'
        }
    
    @staticmethod
    def create_gemini_multipart_content(
        pdf_data: Dict, 
        job_description: str, 
        analysis_instructions: str,
        analysis_level: str = 'deep',
        perspective: str = 'employer'
    ) -> List[Dict]:
        """
        Create Gemini multipart content with PDF inline_data structure.
        
        This is the CORRECT format for Gemini API that prevents 400 errors.
        
        Args:
            pdf_data: Output from prepare_pdf_for_gemini()
            job_description: Job description text
            analysis_instructions: Analysis prompt template
            analysis_level: 'essential' or 'deep'
            perspective: 'candidate' or 'employer'
            
        Returns:
            List of parts for Gemini API multipart content
        """
        # Create parts list with proper Gemini format
        parts = [
            {
                "inline_data": {
                    "mime_type": pdf_data.get('resume_content_type', 'application/pdf'),
                    "data": pdf_data['resume_base64']
                }
            },
            {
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
        
        logger.info(f"Created Gemini multipart content for {analysis_level} {perspective} analysis")
        return parts
    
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
            
        # Check file size limits for Gemini (20MB total request size)
        if analysis_request.resume_file_size > 15 * 1024 * 1024:  # 15MB to leave room for prompts
            logger.error(f"Analysis request {analysis_request.id} PDF too large: {analysis_request.resume_file_size} bytes")
            return False
            
        return True


class GeminiPDFProcessingError(Exception):
    """Custom exception for Gemini PDF processing errors."""
    pass