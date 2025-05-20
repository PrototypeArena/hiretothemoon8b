import logging
import time
import json
from celery import shared_task, group
from django.utils import timezone
from django.db import transaction
from django.conf import settings

from analysis.models import AnalysisRequest, AnalysisResult, AnalysisType
from .base import AnalysisTask

logger = logging.getLogger(__name__)


@shared_task(bind=True, base=AnalysisTask, queue='deep_analysis')
def process_deep_analysis(self, analysis_id):
    """
    Process a Deep analysis (all components).
    This task creates and coordinates the execution of child tasks for each component.
    
    Args:
        analysis_id: UUID of the analysis request
        
    Returns:
        dict: Result summary
    """
    logger.info(f"Starting Deep analysis coordinator for {analysis_id}")
    
    try:
        # Get the analysis request
        analysis = AnalysisRequest.objects.get(id=analysis_id)
        
        # Update analysis status to processing
        self.update_analysis_status(analysis_id, 'processing')
        
        # Get all result records for this analysis
        results = analysis.results.all()
        if not results:
            logger.error(f"Deep analysis {analysis_id} has no result records!")
            self.update_analysis_status(analysis_id, 'failed', "No result records found")
            return {"success": False, "error": "No result records found"}
        
        # Create a list of result IDs and their analysis types
        component_results = [
            (result.id, result.analysis_type.component_type)
            for result in results
        ]
        
        # Create and execute individual component tasks
        tasks = []
        for result_id, component_type in component_results:
            # Create subtask for this component
            task = process_component_analysis.delay(analysis_id, result_id, component_type)
            tasks.append(task.id)
        
        # Create a finalization task that will run after all components are done
        finalize_task = finalize_analysis.delay(analysis_id)
        
        logger.info(f"Deep analysis {analysis_id} tasks created: {tasks}, finalize: {finalize_task.id}")
        return {
            "success": True,
            "message": f"Deep analysis started with {len(tasks)} components",
            "component_tasks": tasks,
            "finalize_task": finalize_task.id
        }
    
    except Exception as e:
        logger.error(f"Error starting Deep analysis {analysis_id}: {str(e)}", exc_info=True)
        
        try:
            # Update analysis status to failed
            self.update_analysis_status(analysis_id, 'failed', str(e))
            
            # Update all result statuses to failed
            for result in AnalysisResult.objects.filter(request_id=analysis_id):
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
            logger.info(f"Retrying Deep analysis {analysis_id} ({self.request.retries + 1}/{self.max_retries})")
            raise self.retry(
                exc=e,
                countdown=self.default_retry_delay * (2 ** self.request.retries)
            )
        
        return {"success": False, "error": str(e)}


@shared_task(bind=True, base=AnalysisTask, queue='deep_analysis')
def process_component_analysis(self, analysis_id, result_id, component_type):
    """
    Process a single component of a Deep analysis.
    This task is called for each component of the analysis.
    
    Args:
        analysis_id: UUID of the analysis request
        result_id: UUID of the component result record
        component_type: Type of component to analyze
        
    Returns:
        dict: Result of the component analysis
    """
    logger.info(f"Processing component {component_type} for analysis {analysis_id}, result {result_id}")
    
    try:
        # Get the analysis result
        result = AnalysisResult.objects.get(id=result_id)
        analysis = result.request
        
        # Update result status to processing
        self.update_result_status(
            result_id=result_id,
            status='processing',
            progress=0.1
        )
        
        # Load prompt template based on perspective and component type
        from analysis.services.prompt_loader import PromptLoader
        from analysis.services.gemini_client import GeminiClient
        
        # Initialize Gemini client
        gemini_client = GeminiClient()
        
        # Prepare combined text for analysis (resume + job description)
        combined_text = f"RESUME:\n{analysis.resume_text}\n\nJOB DESCRIPTION:\n{analysis.job_description}"
        
        try:
            # Load the appropriate prompt template
            prompt_template = PromptLoader.load_prompt(
                component_type=component_type,
                perspective=analysis.perspective,
                analysis_level='deep'
            )
            
            logger.info(f"Loaded prompt template for {component_type} analysis ({analysis.perspective} perspective)")
            
            # Update progress
            self.update_result_status(
                result_id=result_id,
                status='processing',
                progress=0.3
            )
            
            # Call Gemini API with the prompt template and input text
            gemini_response = gemini_client.analyze_component(
                text=combined_text,
                perspective=analysis.perspective,
                component_type=component_type,
                prompt_template=prompt_template
            )
            
            # Update progress
            self.update_result_status(
                result_id=result_id,
                status='processing',
                progress=0.8
            )
            
            # Extract results from Gemini response
            result_data = gemini_response.get('result', {})
            token_count = gemini_response.get('token_count', 0)
            processing_time = gemini_response.get('processing_time', 0)
            
            # Calculate score based on component specific logic
            score = None
            if component_type == 'profile':
                # For profile, we don't have a specific score field
                score = 75  # Default score
            elif component_type == 'skills' and analysis.perspective == 'candidate':
                # For candidate skills, get the overall_score field
                if result_data and isinstance(result_data, list) and len(result_data) > 0:
                    score = result_data[0].get('overall_score')
            elif component_type == 'skills' and analysis.perspective == 'employer':
                # For employer skills, get the overall_score field
                if result_data and isinstance(result_data, list) and len(result_data) > 0:
                    score = result_data[0].get('overall_score')
            elif component_type == 'experience':
                # For experience, get the overall_match_score or overall_score field
                if result_data and isinstance(result_data, list) and len(result_data) > 0:
                    score = result_data[0].get('overall_match_score') or result_data[0].get('overall_score')
            elif component_type in ['culture', 'performance', 'education']:
                # For these components, get the overall_score field
                if result_data and isinstance(result_data, list) and len(result_data) > 0:
                    score = result_data[0].get('overall_score')
            elif component_type == 'turnover':
                # For turnover, get the stability_score or retention_risk_score field
                if result_data and isinstance(result_data, list) and len(result_data) > 0:
                    score = result_data[0].get('stability_score') or result_data[0].get('retention_risk_score')
            elif component_type == 'agility':
                # For agility, get the adaptability_score field
                if result_data and isinstance(result_data, list) and len(result_data) > 0:
                    score = result_data[0].get('adaptability_score')
            elif component_type == 'alignment':
                # For alignment, get the overall_alignment_score field
                if result_data and isinstance(result_data, list) and len(result_data) > 0:
                    score = result_data[0].get('overall_alignment_score')
            else:
                # For any other component, use a default score
                score = 75
            
            # Ensure score is between 0 and 100
            if score is not None:
                score = max(0, min(100, score))
            else:
                score = 75  # Default score if no score was found
            
            # Update result with success
            self.update_result_status(
                result_id=result_id,
                status='completed',
                progress=1.0,
                score=score,
                result_data=result_data,
                token_count=token_count,
                processing_time=processing_time
            )
            
            logger.info(f"Component {component_type} for analysis {analysis_id} completed successfully")
            return {
                "success": True, 
                "component": component_type, 
                "result": result_data,
                "score": score,
                "token_count": token_count,
                "processing_time": processing_time
            }
        
        except ValueError as ve:
            # Handle errors related to prompt template loading
            error_message = f"Error with prompt template for {component_type}: {str(ve)}"
            logger.error(error_message)
            
            # Update result status to failed
            self.update_result_status(
                result_id=result_id,
                status='failed',
                error_message=error_message
            )
            
            # Retry logic for template errors only if it's not a "not found" error
            if "not found" not in str(ve) and self.request.retries < self.max_retries:
                logger.info(f"Retrying component {component_type} for analysis {analysis_id} ({self.request.retries + 1}/{self.max_retries})")
                raise self.retry(
                    exc=ve,
                    countdown=self.default_retry_delay * (2 ** self.request.retries)
                )
            
            return {"success": False, "component": component_type, "error": error_message}
    
    except Exception as e:
        logger.error(f"Error processing component {component_type} for analysis {analysis_id}: {str(e)}", exc_info=True)
        
        try:
            # Update result status to failed
            self.update_result_status(
                result_id=result_id,
                status='failed',
                error_message=str(e)
            )
        except Exception as inner_e:
            logger.error(f"Error updating failed status: {str(inner_e)}", exc_info=True)
        
        # Retry logic
        if self.request.retries < self.max_retries:
            logger.info(f"Retrying component {component_type} for analysis {analysis_id} ({self.request.retries + 1}/{self.max_retries})")
            raise self.retry(
                exc=e,
                countdown=self.default_retry_delay * (2 ** self.request.retries)
            )
        
        return {"success": False, "component": component_type, "error": str(e)}


@shared_task(bind=True, base=AnalysisTask, queue='deep_analysis')
def finalize_analysis(self, analysis_id, component_results=None):
    """
    Finalize a Deep analysis after all components are completed.
    This task checks if all components are done, and if so, marks the analysis as completed.
    It also handles error cases, timeout scenarios, and calculates overall metrics.
    
    Args:
        analysis_id: UUID of the analysis request
        component_results: Optional list of component results (when used with chord)
        
    Returns:
        dict: Final result summary
    """
    logger.info(f"Finalizing analysis {analysis_id}")
    
    try:
        from analysis.models import AnalysisRequest, AnalysisResult
        from django.db.models import Avg, Count, Q, Sum
        
        # Get the analysis request with a select_for_update to prevent race conditions
        with transaction.atomic():
            analysis = AnalysisRequest.objects.select_for_update().get(id=analysis_id)
            
            # Get the current status of all components
            total_components = analysis.results.count()
            completed_components = analysis.results.filter(status='completed').count()
            failed_components = analysis.results.filter(status='failed').count()
            pending_components = analysis.results.filter(status='pending').count()
            processing_components = analysis.results.filter(status='processing').count()
            
            # Calculate how long the analysis has been running
            if analysis.started_at:
                running_time = (timezone.now() - analysis.started_at).total_seconds()
            else:
                running_time = 0
            
            max_allowed_time = settings.ANALYSIS_SETTINGS.get('DEEP_ANALYSIS_TIMEOUT_SECONDS', 600)
            
            # Check if analysis has timed out
            if running_time > max_allowed_time and (pending_components > 0 or processing_components > 0):
                logger.warning(f"Analysis {analysis_id} has timed out after {running_time} seconds")
                
                # Mark all pending/processing components as failed
                for result in analysis.results.filter(Q(status='pending') | Q(status='processing')):
                    self.update_result_status(
                        result_id=result.id,
                        status='failed',
                        error_message=f"Component timed out after {running_time} seconds"
                    )
                
                # Mark analysis as failed
                analysis.status = 'failed'
                analysis.completed_at = timezone.now()
                analysis.error_message = f"Analysis timed out after {running_time} seconds"
                analysis.save()
                
                # Refund credits
                self.refund_credit_reservation(analysis)
                
                return {
                    "success": False, 
                    "status": "failed", 
                    "error": f"Analysis timed out after {running_time} seconds"
                }
            
            # Check if all components are complete or we have some failures
            if completed_components + failed_components == total_components:
                # All components are either complete or failed
                
                # If all components failed, mark the analysis as failed
                if failed_components == total_components:
                    logger.error(f"All components for analysis {analysis_id} failed")
                    
                    analysis.status = 'failed'
                    analysis.completed_at = timezone.now()
                    analysis.error_message = "All analysis components failed to complete"
                    analysis.save()
                    
                    # Refund credits
                    self.refund_credit_reservation(analysis)
                    
                    return {
                        "success": False, 
                        "status": "failed", 
                        "error": "All analysis components failed to complete"
                    }
                
                # If some components failed but not all, we can still mark as completed
                # but with a warning about partial results
                if failed_components > 0:
                    logger.warning(f"Analysis {analysis_id} completed with {failed_components} failed components")
                    message = f"{completed_components} of {total_components} components completed successfully"
                else:
                    logger.info(f"Analysis {analysis_id} completed successfully")
                    message = "All components completed successfully"
                
                # Calculate overall score (average of component scores)
                avg_score = analysis.results.filter(
                    status='completed', 
                    score__isnull=False
                ).aggregate(avg_score=Avg('score'))
                
                overall_score = avg_score.get('avg_score')
                if overall_score is not None:
                    overall_score = round(overall_score, 2)
                
                # Calculate total token usage and processing time
                total_tokens = analysis.results.filter(
                    token_count__isnull=False
                ).aggregate(total=Sum('token_count')).get('total', 0) or 0
                
                total_processing_time = analysis.results.filter(
                    processing_time__isnull=False
                ).aggregate(total=Sum('processing_time')).get('total', 0) or 0
                
                # Create summary for the analysis
                summary = {
                    "total_components": total_components,
                    "completed_components": completed_components,
                    "failed_components": failed_components,
                    "overall_score": overall_score,
                    "total_tokens": total_tokens,
                    "processing_time": total_processing_time
                }
                
                # Generate a human-readable summary for display
                human_summary = (
                    f"Analysis completed with {completed_components}/{total_components} components. "
                    f"Overall score: {overall_score if overall_score is not None else 'N/A'}. "
                    f"Total tokens: {total_tokens}. "
                    f"Processing time: {total_processing_time:.2f}s."
                )
                
                # Update analysis with completion information
                analysis.status = 'completed'
                analysis.completed_at = timezone.now()
                analysis.overall_score = overall_score
                analysis.summary = human_summary
                analysis.save()
                
                # Consume credits
                self.consume_credit_reservation(analysis)
                
                return {
                    "success": True,
                    "status": "completed",
                    "message": message,
                    "summary": summary
                }
            
            # If we get here, then some components are still in progress
            # Schedule this task to run again after a delay
            progress_percentage = (completed_components + failed_components) / total_components * 100
            logger.info(f"Analysis {analysis_id} is still in progress ({progress_percentage:.1f}% done)")
            
            # Increase the countdown time based on how many retries we've done
            # This implements an exponential backoff strategy
            retry_count = self.request.retries if hasattr(self.request, 'retries') else 0
            base_countdown = 5  # 5 seconds initial delay
            countdown = base_countdown * (2 ** retry_count)
            countdown = min(countdown, 60)  # Cap at 60 seconds
            
            finalize_analysis.apply_async(
                args=[analysis_id],
                countdown=countdown
            )
            
            return {
                "success": True, 
                "status": "in_progress", 
                "progress": progress_percentage,
                "completed": completed_components,
                "total": total_components,
                "failed": failed_components
            }
    
    except Exception as e:
        logger.error(f"Error finalizing analysis {analysis_id}: {str(e)}", exc_info=True)
        
        try:
            # Update analysis status to failed
            self.update_analysis_status(analysis_id, 'failed', f"Finalization error: {str(e)}")
            
            # Refund the credit reservation
            analysis = AnalysisRequest.objects.get(id=analysis_id)
            self.refund_credit_reservation(analysis)
        except Exception as inner_e:
            logger.error(f"Error updating failed status: {str(inner_e)}", exc_info=True)
        
        # Retry logic for unexpected errors
        if self.request.retries < self.max_retries:
            logger.info(f"Retrying finalize_analysis for {analysis_id} ({self.request.retries + 1}/{self.max_retries})")
            raise self.retry(
                exc=e,
                countdown=self.default_retry_delay * (2 ** self.request.retries)
            )
        
        return {"success": False, "error": str(e)}