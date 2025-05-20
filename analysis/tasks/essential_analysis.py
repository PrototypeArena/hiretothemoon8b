import logging
import time
import json
import os
from celery import shared_task
from django.utils import timezone
from django.db import transaction
from django.conf import settings

from analysis.models import AnalysisRequest, AnalysisResult, AnalysisType
from analysis.services.gemini_client import GeminiClient
from .base import AnalysisTask

logger = logging.getLogger(__name__)


@shared_task(bind=True, base=AnalysisTask, queue='essential_analysis')
def process_essential_analysis(self, analysis_id):
    """
    Process an Essential analysis (profile only).
    This makes a single call to the Gemini API with the appropriate prompt template.
    
    Args:
        analysis_id: UUID of the analysis request
        
    Returns:
        dict: Result of the analysis
    """
    logger.info(f"Starting Essential analysis for {analysis_id}")
    
    try:
        # Get the analysis request
        analysis = AnalysisRequest.objects.get(id=analysis_id)
        
        # Update analysis status to processing
        self.update_analysis_status(analysis_id, 'processing')
        
        # Get the result record (should be only one for Essential analysis)
        result = analysis.results.first()
        if not result:
            logger.error(f"Essential analysis {analysis_id} has no result record!")
            self.update_analysis_status(analysis_id, 'failed', "No result record found")
            return {"success": False, "error": "No result record found"}
        
        # Update result status to processing
        self.update_result_status(
            result_id=result.id,
            status='processing',
            progress=0.1
        )
        
        # Get the perspective (candidate or employer)
        perspective = analysis.perspective
        if perspective == 'both':
            # Default to candidate for now if user has 'both' option
            # This could be updated to perform both perspectives in the future
            perspective = 'candidate'
        
        # Load the appropriate prompt template
        prompt_template_path = None
        try:
            # Get template path from settings
            templates_dir = settings.ANALYSIS_SETTINGS['PROMPT_TEMPLATES_DIR'][perspective]['essential']
            
            # Get the profile template
            if result.analysis_type.component_type == 'profile':
                file_path = os.path.join(templates_dir, 'candidate_profile_prompt.py' 
                                         if perspective == 'candidate' 
                                         else 'employer_profile_prompt.py')
                
                # Load the template
                template_content = {}
                with open(file_path, 'r') as file:
                    exec(file.read(), template_content)
                
                prompt_template = template_content.get('profile_analysis')
                if not prompt_template:
                    raise ValueError(f"Could not load profile analysis prompt template from {file_path}")
            else:
                raise ValueError(f"Unsupported analysis component type: {result.analysis_type.component_type}")
        
        except Exception as e:
            logger.error(f"Error loading prompt template: {str(e)}", exc_info=True)
            self.update_analysis_status(analysis_id, 'failed', f"Error loading prompt template: {str(e)}")
            self.update_result_status(
                result_id=result.id,
                status='failed',
                error_message=f"Error loading prompt template: {str(e)}"
            )
            self.refund_credit_reservation(analysis)
            return {"success": False, "error": f"Error loading prompt template: {str(e)}"}
        
        # Prepare input text by combining resume and job description
        input_text = f"""
        === RESUME ===
        {analysis.resume_text}
        
        === JOB DESCRIPTION ===
        {analysis.job_description}
        """
        
        # Update progress
        self.update_result_status(
            result_id=result.id,
            status='processing',
            progress=0.3
        )
        
        # Initialize Gemini client
        gemini_client = GeminiClient()
        
        try:
            # Make the API call
            api_response = gemini_client.analyze_essential(
                text=input_text,
                perspective=perspective,
                prompt_template=prompt_template
            )
            
            # Extract results and metrics
            analysis_result = api_response["result"]
            token_count = api_response.get("token_count", 0)
            processing_time = api_response.get("processing_time", 0)
            
            # Calculate a match score based on the response
            # For candidate perspective, take it from the first strength
            if perspective == 'candidate':
                # Take the match score from strengths if available, otherwise use 0.75 as default
                match_score = 0.75
                if isinstance(analysis_result, list) and len(analysis_result) > 0:
                    # Extract summary from the result data if available
                    summary = "Analysis completed successfully."
                    
                    # Since the structure is complex, we'll try to fetch the essential information
                    # but provide fallbacks if the structure isn't as expected
                    try:
                        # Take the first item and get a match score
                        result_data = analysis_result[0]
                        
                        # Find the average of all strengths vs improvements as a score
                        strengths_count = len(result_data.get("strengths", []))
                        improvements_count = len(result_data.get("improvement_areas", []))
                        total = strengths_count + improvements_count
                        if total > 0:
                            match_score = round(strengths_count / total, 2)
                            # Make sure it's in the 0.6-0.9 range for a reasonable score
                            match_score = max(0.6, min(0.9, match_score))
                        
                        # Create a summary from interview strategy if available
                        if "interview_strategy" in result_data and len(result_data["interview_strategy"]) > 0:
                            summary = result_data["interview_strategy"][0][:200]  # Limit length
                    except (KeyError, IndexError, TypeError) as e:
                        logger.warning(f"Error extracting match score from result: {str(e)}")
            else:
                # For employer perspective, calculate based on green vs red flags
                match_score = 0.75
                if isinstance(analysis_result, list) and len(analysis_result) > 0:
                    # Extract summary from the result data if available
                    summary = "Analysis completed successfully."
                    
                    try:
                        # Take the first item and calculate a score
                        result_data = analysis_result[0]
                        
                        # Find the ratio of green flags to total flags as a score
                        green_flags_count = len(result_data.get("green_flags", []))
                        red_flags_count = len(result_data.get("red_flags", []))
                        total_flags = green_flags_count + red_flags_count
                        if total_flags > 0:
                            match_score = round(green_flags_count / total_flags, 2)
                            # Make sure it's in the 0.6-0.9 range for a reasonable score
                            match_score = max(0.6, min(0.9, match_score))
                        
                        # Create a summary from interview rubric if available
                        if "interview_rubric" in result_data and len(result_data["interview_rubric"]) > 0:
                            summary = result_data["interview_rubric"][0][:200]  # Limit length
                    except (KeyError, IndexError, TypeError) as e:
                        logger.warning(f"Error extracting match score from result: {str(e)}")
            
            # Update result with success
            self.update_result_status(
                result_id=result.id,
                status='completed',
                progress=1.0,
                score=match_score,
                result_data=analysis_result,
                token_count=token_count,
                processing_time=processing_time
            )
            
            # Mark the analysis as completed
            analysis.status = 'completed'
            analysis.completed_at = timezone.now()
            analysis.overall_score = match_score
            analysis.summary = summary if 'summary' in locals() else "Analysis completed successfully."
            analysis.save(update_fields=['status', 'completed_at', 'overall_score', 'summary', 'updated_at'])
            
            # Consume the credit reservation
            self.consume_credit_reservation(analysis)
            
            logger.info(f"Essential analysis {analysis_id} completed successfully with score {match_score}")
            return {"success": True, "result": analysis_result}
            
        except Exception as api_error:
            logger.error(f"Error calling Gemini API: {str(api_error)}", exc_info=True)
            self.update_analysis_status(analysis_id, 'failed', f"Error calling Gemini API: {str(api_error)}")
            self.update_result_status(
                result_id=result.id,
                status='failed',
                error_message=f"Error calling Gemini API: {str(api_error)}"
            )
            
            # Retry logic for API errors
            if self.request.retries < self.max_retries:
                logger.info(f"Retrying Essential analysis {analysis_id} after API error ({self.request.retries + 1}/{self.max_retries})")
                raise self.retry(
                    exc=api_error,
                    countdown=self.default_retry_delay * (2 ** self.request.retries)
                )
            
            # Refund credits if all retries failed
            self.refund_credit_reservation(analysis)
            return {"success": False, "error": f"Error calling Gemini API: {str(api_error)}"}
    
    except Exception as e:
        logger.error(f"Error processing Essential analysis {analysis_id}: {str(e)}", exc_info=True)
        
        try:
            # Update analysis status to failed
            self.update_analysis_status(analysis_id, 'failed', str(e))
            
            # Update result status to failed
            result = AnalysisResult.objects.filter(request_id=analysis_id).first()
            if result:
                self.update_result_status(
                    result_id=result.id,
                    status='failed',
                    error_message=str(e)
                )
            
            # Refund the credit reservation
            analysis = AnalysisRequest.objects.get(id=analysis_id)
            self.refund_credit_reservation(analysis)
        except Exception as inner_e:
            logger.error(f"Error updating failed status: {str(inner_e)}", exc_info=True)
        
        # Retry logic
        if self.request.retries < self.max_retries:
            logger.info(f"Retrying Essential analysis {analysis_id} ({self.request.retries + 1}/{self.max_retries})")
            raise self.retry(
                exc=e,
                countdown=self.default_retry_delay * (2 ** self.request.retries)
            )
        
        return {"success": False, "error": str(e)}