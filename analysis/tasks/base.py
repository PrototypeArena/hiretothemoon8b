import logging
import time
import json
import traceback
from datetime import datetime
from functools import wraps
from celery import Task, shared_task, group, chain
from celery.exceptions import SoftTimeLimitExceeded, Retry
from django.conf import settings
from django.db import transaction, DatabaseError
from django.utils import timezone

logger = logging.getLogger(__name__)


class BaseAnalysisTask(Task):
    """
    Base task class for all analysis tasks.
    Provides common functionality for error handling, logging, and metrics.
    """
    
    # Default retry settings
    max_retries = settings.ANALYSIS_SETTINGS.get('TASK_MAX_RETRIES', 3)
    default_retry_delay = settings.ANALYSIS_SETTINGS.get('TASK_RETRY_DELAY', 5)
    
    # Soft and hard time limits
    soft_time_limit = settings.ANALYSIS_SETTINGS.get('ANALYSIS_TIMEOUT_SECONDS', 300)
    time_limit = settings.ANALYSIS_SETTINGS.get('ANALYSIS_TIMEOUT_SECONDS', 300) + 30
    
    def on_success(self, retval, task_id, args, kwargs):
        """Log successful task execution."""
        logger.info(
            f"Task {self.name}[{task_id}] completed successfully. "
            f"Args: {args}, Kwargs: {kwargs}"
        )
        return super().on_success(retval, task_id, args, kwargs)
    
    def on_failure(self, exc, task_id, args, kwargs, einfo):
        """Log task failure and handle specific error cases."""
        error_msg = f"Task {self.name}[{task_id}] failed: {exc}"
        logger.error(
            error_msg,
            extra={
                'task_id': task_id,
                'args': args,
                'kwargs': kwargs,
                'exception': str(exc),
                'traceback': einfo.traceback if einfo else None
            }
        )
        
        # Handle specific error types if needed
        if isinstance(exc, DatabaseError):
            # Log database errors separately for monitoring
            logger.critical(
                f"Database error in task {self.name}[{task_id}]: {exc}",
                exc_info=True
            )
        
        return super().on_failure(exc, task_id, args, kwargs, einfo)
    
    def on_retry(self, exc, task_id, args, kwargs, einfo):
        """Log task retry."""
        retry_count = self.request.retries if hasattr(self.request, 'retries') else 0
        logger.warning(
            f"Task {self.name}[{task_id}] is being retried due to {exc}. "
            f"Retry count: {retry_count}/{self.max_retries}"
        )
        return super().on_retry(exc, task_id, args, kwargs, einfo)
    
    def __call__(self, *args, **kwargs):
        """Add timing and error handling to task execution."""
        start_time = time.time()
        
        try:
            # Execute the task
            result = super().__call__(*args, **kwargs)
            
            # Record execution time
            execution_time = time.time() - start_time
            logger.info(
                f"Task {self.name}[{self.request.id}] executed in {execution_time:.2f}s"
            )
            
            return result
            
        except SoftTimeLimitExceeded as exc:
            # Handle timeout separately
            execution_time = time.time() - start_time
            logger.error(
                f"Task {self.name}[{self.request.id}] exceeded time limit "
                f"({execution_time:.2f}s > {self.soft_time_limit}s): {exc}"
            )
            
            # Try to perform cleanup if needed
            self.on_timeout(args, kwargs, execution_time)
            
            # Re-raise the exception for Celery to handle
            raise
            
        except Exception as exc:
            # Handle other exceptions
            execution_time = time.time() - start_time
            
            # Log the error with execution time
            logger.error(
                f"Task {self.name}[{self.request.id}] failed after {execution_time:.2f}s: {exc}",
                exc_info=True
            )
            
            # Raise the exception for Celery to handle
            raise
    
    def on_timeout(self, args, kwargs, execution_time):
        """
        Handle task timeout.
        Override this method in subclasses to perform cleanup on timeout.
        """
        logger.warning(
            f"Task {self.name}[{self.request.id}] timed out after {execution_time:.2f}s. "
            f"Args: {args}, Kwargs: {kwargs}"
        )


class AnalysisTask(BaseAnalysisTask):
    """
    Task class for analysis-specific operations.
    Adds functionality for updating analysis status and handling credits.
    """
    
    def update_analysis_status(self, analysis_id, status, error_message=None, progress=None):
        """
        Update the status of an analysis request.
        
        Args:
            analysis_id: UUID of the analysis request
            status: New status ('pending', 'processing', 'completed', 'failed', 'cancelled')
            error_message: Optional error message to record
            progress: Optional progress value (0.0 to 1.0)
        """
        from analysis.models import AnalysisRequest
        
        try:
            with transaction.atomic():
                analysis = AnalysisRequest.objects.select_for_update().get(id=analysis_id)
                
                # Update status
                analysis.status = status
                
                # Update timestamps
                if status == 'processing' and not analysis.started_at:
                    analysis.started_at = timezone.now()
                elif status in ['completed', 'failed', 'cancelled'] and not analysis.completed_at:
                    analysis.completed_at = timezone.now()
                
                # Update error message if provided
                if error_message:
                    analysis.error_message = error_message
                
                # Save changes
                analysis.save(update_fields=[
                    'status', 
                    'error_message' if error_message else None,
                    'started_at' if status == 'processing' and not analysis.started_at else None,
                    'completed_at' if status in ['completed', 'failed', 'cancelled'] and not analysis.completed_at else None,
                    'updated_at'
                ])
                
                logger.info(f"Updated analysis {analysis_id} status to {status}")
                return True
        
        except Exception as e:
            logger.error(f"Error updating analysis status: {e}", exc_info=True)
            return False
    
    def update_result_status(self, result_id, status, progress=None, error_message=None,
                            score=None, result_data=None, token_count=None, processing_time=None):
        """
        Update the status and data of an analysis result.
        
        Args:
            result_id: UUID of the analysis result
            status: New status ('pending', 'processing', 'completed', 'failed')
            progress: Optional progress value (0.0 to 1.0)
            error_message: Optional error message to record
            score: Optional score from the analysis
            result_data: Optional JSON result data
            token_count: Optional token count from the LLM
            processing_time: Optional processing time in seconds
        """
        from analysis.models import AnalysisResult
        
        try:
            with transaction.atomic():
                result = AnalysisResult.objects.select_for_update().get(id=result_id)
                
                # Update status
                result.status = status
                
                # Update progress if provided
                if progress is not None:
                    result.progress = progress
                
                # Update timestamps
                if status == 'processing' and not result.started_at:
                    result.started_at = timezone.now()
                elif status in ['completed', 'failed'] and not result.completed_at:
                    result.completed_at = timezone.now()
                
                # Update error message if provided
                if error_message:
                    result.error_message = error_message
                
                # Update result data if provided
                if score is not None:
                    result.score = score
                    
                if result_data is not None:
                    result.result_data = result_data
                    
                if token_count is not None:
                    result.token_count = token_count
                    
                if processing_time is not None:
                    result.processing_time = processing_time
                
                # Prepare fields to update
                fields_to_update = ['status', 'updated_at']
                
                if progress is not None:
                    fields_to_update.append('progress')
                    
                if status == 'processing' and not result.started_at:
                    fields_to_update.append('started_at')
                    
                if status in ['completed', 'failed'] and not result.completed_at:
                    fields_to_update.append('completed_at')
                    
                if error_message:
                    fields_to_update.append('error_message')
                    
                if score is not None:
                    fields_to_update.append('score')
                    
                if result_data is not None:
                    fields_to_update.append('result_data')
                    
                if token_count is not None:
                    fields_to_update.append('token_count')
                    
                if processing_time is not None:
                    fields_to_update.append('processing_time')
                
                # Save changes
                result.save(update_fields=fields_to_update)
                
                logger.info(f"Updated result {result_id} status to {status}")
                return True
        
        except Exception as e:
            logger.error(f"Error updating result status: {e}", exc_info=True)
            return False
    
    def check_analysis_completion(self, analysis_id):
        """
        Check if all components of an analysis are complete.
        If all components are complete, mark the analysis as completed.
        If any component failed, mark the analysis as failed.
        
        Args:
            analysis_id: UUID of the analysis request
            
        Returns:
            bool: True if analysis is complete, False otherwise
        """
        from analysis.models import AnalysisRequest
        
        try:
            with transaction.atomic():
                analysis = AnalysisRequest.objects.select_for_update().get(id=analysis_id)
                
                # Count total and completed components
                total_components = analysis.results.count()
                completed_components = analysis.results.filter(status='completed').count()
                failed_components = analysis.results.filter(status='failed').count()
                
                # If no components, something is wrong
                if total_components == 0:
                    logger.error(f"Analysis {analysis_id} has no components!")
                    return False
                
                # If all components are complete, mark analysis as completed
                if completed_components == total_components:
                    # Calculate overall score as average of component scores
                    scores = [result.score for result in analysis.results.all() if result.score is not None]
                    overall_score = sum(scores) / len(scores) if scores else None
                    
                    # Update analysis
                    analysis.status = 'completed'
                    analysis.completed_at = timezone.now()
                    analysis.overall_score = overall_score
                    
                    # Create summary if needed (for now we'll skip this)
                    
                    # Save changes
                    analysis.save(update_fields=['status', 'completed_at', 'overall_score', 'updated_at'])
                    
                    # Consume credit reservation
                    self.consume_credit_reservation(analysis)
                    
                    logger.info(f"Analysis {analysis_id} completed with score {overall_score}")
                    return True
                
                # If any components failed and no more pending/processing components, mark as failed
                elif failed_components > 0 and completed_components + failed_components == total_components:
                    # Update analysis
                    analysis.status = 'failed'
                    analysis.completed_at = timezone.now()
                    analysis.error_message = "One or more components failed to complete."
                    
                    # Save changes
                    analysis.save(update_fields=['status', 'completed_at', 'error_message', 'updated_at'])
                    
                    # Refund credit reservation
                    self.refund_credit_reservation(analysis)
                    
                    logger.warning(f"Analysis {analysis_id} failed due to component failures")
                    return False
                
                # Analysis is still in progress
                return False
        
        except Exception as e:
            logger.error(f"Error checking analysis completion: {e}", exc_info=True)
            return False
    
    def consume_credit_reservation(self, analysis):
        """
        Consume the credit reservation for a completed analysis.
        
        Args:
            analysis: AnalysisRequest object
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            from credits.services import CreditService
            
            if analysis.credit_reservation:
                CreditService.consume_reservation(
                    reservation_id=analysis.credit_reservation,
                    analysis_id=analysis.id,
                    description=f"Credits consumed for {analysis.get_analysis_level_display()} analysis"
                )
                logger.info(f"Consumed credit reservation {analysis.credit_reservation} for analysis {analysis.id}")
                return True
            else:
                logger.warning(f"No credit reservation found for analysis {analysis.id}")
                return False
        
        except Exception as e:
            logger.error(f"Error consuming credit reservation: {e}", exc_info=True)
            return False
    
    def refund_credit_reservation(self, analysis):
        """
        Refund the credit reservation for a failed or cancelled analysis.
        
        Args:
            analysis: AnalysisRequest object
            
        Returns:
            bool: True if successful, False otherwise
        """
        try:
            from credits.services import CreditService
            
            if analysis.credit_reservation:
                reason = f"Analysis {analysis.id} {analysis.status} - credits refunded"
                CreditService.refund_reservation(
                    reservation_id=analysis.credit_reservation,
                    reason=reason
                )
                logger.info(f"Refunded credit reservation {analysis.credit_reservation} for analysis {analysis.id}")
                return True
            else:
                logger.warning(f"No credit reservation found for analysis {analysis.id}")
                return False
        
        except Exception as e:
            logger.error(f"Error refunding credit reservation: {e}", exc_info=True)
            return False


# Helper function to create task chains and groups
def create_analysis_workflow(analysis_id, component_results):
    """
    Create a Celery workflow for executing an analysis with multiple components.
    
    Args:
        analysis_id: UUID of the analysis request
        component_results: List of (result_id, analysis_type) tuples for each component
        
    Returns:
        Celery workflow object (group or chain)
    """
    from .essential_analysis import process_essential_analysis
    from .deep_analysis import process_component_analysis, finalize_analysis
    
    # Create tasks for each component
    component_tasks = []
    for result_id, analysis_type in component_results:
        task = process_component_analysis.s(analysis_id, result_id, analysis_type)
        component_tasks.append(task)
    
    # Create a group for parallel execution of components
    components_group = group(component_tasks)
    
    # Chain with finalization task
    workflow = chain(
        components_group,
        finalize_analysis.s(analysis_id)
    )
    
    return workflow