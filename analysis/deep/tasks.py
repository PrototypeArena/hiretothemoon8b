# ====================================================================
# DEEP ANALYSIS CELERY TASKS - ASYNC PROCESSING
# ====================================================================

import logging
from celery import shared_task
from django.utils import timezone

from ..models import AnalysisRequest
from .orchestrator import DeepAnalysisOrchestrator

logger = logging.getLogger('analysis.deep')


@shared_task(bind=True, max_retries=3, default_retry_delay=60)
def process_deep_analysis_task(self, request_id: str):
    """
    Celery task to process a complete deep analysis request.
    
    Handles all 10 analysis components asynchronously.
    
    Args:
        request_id: UUID of the AnalysisRequest to process
        
    Returns:
        dict: Processing results summary
    """
    logger.info(f"Starting deep analysis task for request {request_id}")
    
    try:
        # Validate request exists and is in correct state
        try:
            analysis_request = AnalysisRequest.objects.get(
                id=request_id,
                analysis_level='deep'
            )
        except AnalysisRequest.DoesNotExist:
            logger.error(f"Deep analysis request not found: {request_id}")
            raise ValueError(f"Analysis request {request_id} not found")
        
        # Update task tracking
        analysis_request.task_id = self.request.id
        analysis_request.status = 'processing'
        analysis_request.started_at = timezone.now()
        analysis_request.save()
        
        # Initialize orchestrator and process all analyses
        orchestrator = DeepAnalysisOrchestrator()
        processing_results = orchestrator.process_all_analyses(request_id)
        
        # Count successes and failures
        successful_components = sum(1 for success in processing_results.values() if success)
        total_components = len(processing_results)
        
        # Update final request status
        analysis_request.refresh_from_db()
        if successful_components == total_components:
            final_status = 'completed'
        elif successful_components > 0:
            final_status = 'completed'  # Partial success still counts as completed
        else:
            final_status = 'failed'
        
        analysis_request.status = final_status
        analysis_request.completed_at = timezone.now()
        analysis_request.save()
        
        # Prepare task result
        task_result = {
            'request_id': request_id,
            'status': final_status,
            'total_components': total_components,
            'successful_components': successful_components,
            'failed_components': total_components - successful_components,
            'processing_results': processing_results,
            'duration_seconds': (
                analysis_request.completed_at - analysis_request.started_at
            ).total_seconds() if analysis_request.completed_at and analysis_request.started_at else None
        }
        
        logger.info(f"Deep analysis task completed for request {request_id}: "
                   f"{successful_components}/{total_components} components successful")
        
        return task_result
        
    except Exception as e:
        logger.error(f"Critical error in deep analysis task for request {request_id}: {str(e)}", 
                    exc_info=True)
        
        # Update request status to failed
        try:
            analysis_request = AnalysisRequest.objects.get(id=request_id)
            analysis_request.status = 'failed'
            analysis_request.error_message = str(e)
            analysis_request.completed_at = timezone.now()
            analysis_request.save()
        except Exception as update_error:
            logger.error(f"Failed to update request status after error: {str(update_error)}")
        
        # Retry logic for temporary failures
        if self.request.retries < self.max_retries:
            logger.info(f"Retrying deep analysis task for request {request_id} "
                       f"(attempt {self.request.retries + 1}/{self.max_retries})")
            raise self.retry(countdown=60 * (self.request.retries + 1))
        
        # Final failure
        logger.error(f"Deep analysis task failed permanently for request {request_id}")
        raise


@shared_task(bind=True)
def cleanup_expired_deep_analysis_tasks(self):
    """
    Cleanup task to handle stuck or expired deep analysis requests.
    
    Should be run periodically to clean up any requests that have been
    stuck in 'processing' state for too long.
    """
    from datetime import timedelta
    
    logger.info("Starting cleanup of expired deep analysis tasks")
    
    # Find requests stuck in processing for more than 2 hours
    cutoff_time = timezone.now() - timedelta(hours=2)
    
    stuck_requests = AnalysisRequest.objects.filter(
        analysis_level='deep',
        status='processing',
        started_at__lt=cutoff_time
    )
    
    cleaned_count = 0
    for request in stuck_requests:
        logger.warning(f"Cleaning up stuck deep analysis request {request.id}")
        
        # Mark as failed and update timestamps
        request.status = 'failed'
        request.error_message = 'Analysis timed out during processing'
        request.completed_at = timezone.now()
        request.save()
        
        # Also mark any pending analysis results as failed
        request.results.filter(status__in=['pending', 'processing']).update(
            status='failed',
            error_message='Parent analysis timed out',
            completed_at=timezone.now()
        )
        
        cleaned_count += 1
    
    logger.info(f"Cleaned up {cleaned_count} expired deep analysis tasks")
    return {
        'cleaned_requests': cleaned_count,
        'cutoff_time': cutoff_time.isoformat()
    }


@shared_task
def validate_deep_analysis_system(self):
    """
    System validation task to ensure deep analysis components are working.
    
    Can be run periodically or on-demand to validate:
    - Prompt files are accessible
    - Claude AI integration is working
    - Database connectivity is good
    """
    logger.info("Starting deep analysis system validation")
    
    validation_results = {
        'timestamp': timezone.now().isoformat(),
        'prompts': {},
        'claude_api': False,
        'database': False
    }
    
    try:
        # Test prompt loading
        from .prompt_manager import DeepAnalysisPromptManager
        prompt_manager = DeepAnalysisPromptManager()
        validation_results['prompts'] = prompt_manager.validate_prompts()
        
        # Test Claude AI connectivity
        from .orchestrator import DeepAnalysisOrchestrator
        orchestrator = DeepAnalysisOrchestrator()
        
        try:
            # Simple test prompt
            test_response = orchestrator._call_claude_ai(
                "Please respond with a simple JSON object: {\"test\": \"success\"}",
                "system_test"
            )
            validation_results['claude_api'] = "success" in test_response.lower()
        except Exception as e:
            logger.error(f"Claude API validation failed: {str(e)}")
            validation_results['claude_api'] = False
        
        # Test database connectivity
        try:
            from ..models import AnalysisType
            deep_types_count = AnalysisType.objects.filter(analysis_level='deep').count()
            validation_results['database'] = deep_types_count >= 10
            validation_results['deep_analysis_types_count'] = deep_types_count
        except Exception as e:
            logger.error(f"Database validation failed: {str(e)}")
            validation_results['database'] = False
        
        # Overall system health
        validation_results['system_healthy'] = (
            all(validation_results['prompts'].values()) and
            validation_results['claude_api'] and
            validation_results['database']
        )
        
        logger.info(f"Deep analysis system validation completed. "
                   f"System healthy: {validation_results['system_healthy']}")
        
        return validation_results
        
    except Exception as e:
        logger.error(f"System validation failed: {str(e)}", exc_info=True)
        validation_results['error'] = str(e)
        validation_results['system_healthy'] = False
        return validation_results