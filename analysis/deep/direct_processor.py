# ====================================================================
# DEEP ANALYSIS DIRECT PROCESSOR - SYNCHRONOUS PROCESSING
# Based on essential analysis pattern, handles 10 components sequentially
# ====================================================================

import logging
import json
from typing import Dict, List, Optional
from django.utils import timezone
from django.db import transaction

from ..models import AnalysisRequest, AnalysisResult, AnalysisType
from .orchestrator import DeepAnalysisOrchestrator
from .prompt_manager import DeepAnalysisPromptManager

logger = logging.getLogger('analysis.deep')


class DeepAnalysisDirectProcessor:
    """
    Synchronous processor for deep analysis - processes all 10 components immediately.
    Based on essential analysis pattern but handles multiple components.
    
    NO CELERY REQUIRED - runs in Django request thread.
    """
    
    # 10 Deep Analysis Component Types (same as service.py)
    DEEP_ANALYSIS_COMPONENTS = [
        'profile',      # Master overview - displayed at top
        'skills',       # Technical and soft skills analysis
        'experience',   # Work history and achievements  
        'culture',      # Cultural fit and preferences
        'performance',  # Job performance prediction
        'education',    # Educational qualifications
        'salary',       # Compensation analysis
        'turnover',     # Retention risk assessment
        'agility',      # Adaptability and learning
        'alignment'     # Overall job alignment
    ]
    
    def __init__(self):
        self.orchestrator = DeepAnalysisOrchestrator()
        self.prompt_manager = DeepAnalysisPromptManager()
    
    def process_deep_analysis_direct(self, analysis_request_id: str) -> Dict:
        """
        DIRECT PROCESSING: Process deep analysis immediately using Claude API.
        NO CELERY - runs synchronously in Django request.
        
        Args:
            analysis_request_id: UUID of the AnalysisRequest with 10 AnalysisResult records
            
        Returns:
            dict: Processing results summary
        """
        logger.info(f"Starting direct deep analysis processing for request {analysis_request_id}")
        
        try:
            # Get the analysis request with 10 analysis results
            analysis_request = AnalysisRequest.objects.get(
                id=analysis_request_id,
                analysis_level='deep'
            )
            
            # Validate we have the required data
            if not analysis_request.resume_pdf_data:
                raise Exception("Resume PDF data not found in database")
            
            if not analysis_request.job_description:
                raise Exception("Job description not found")
            
            # Update main request status to processing
            analysis_request.status = 'processing'
            analysis_request.started_at = timezone.now()
            analysis_request.save(update_fields=['status', 'started_at'])
            
            logger.info(f"Processing {analysis_request.results.count()} deep analysis components")
            
            # Get all pending analysis results
            analysis_results = analysis_request.results.filter(status='pending').select_related('analysis_type')
            
            if analysis_results.count() != 10:
                logger.warning(f"Expected 10 components, found {analysis_results.count()}")
            
            # Process each component sequentially using orchestrator's single analysis method
            processing_results = {}
            successful_count = 0
            
            for analysis_result in analysis_results:
                component_type = analysis_result.analysis_type.component_type
                logger.info(f"Processing component: {component_type}")
                
                try:
                    # Update component status to processing
                    analysis_result.status = 'processing'
                    analysis_result.started_at = timezone.now()
                    analysis_result.save(update_fields=['status', 'started_at'])
                    
                    # Use orchestrator's single analysis processing
                    success = self.orchestrator._process_single_analysis(analysis_request, analysis_result)
                    processing_results[component_type] = success
                    
                    if success:
                        successful_count += 1
                        logger.info(f"✓ Completed {component_type} analysis")
                    else:
                        logger.error(f"✗ Failed {component_type} analysis")
                        
                except Exception as component_error:
                    logger.error(f"Error processing {component_type}: {str(component_error)}", exc_info=True)
                    
                    # Mark component as failed
                    analysis_result.status = 'failed'
                    analysis_result.error_message = str(component_error)
                    analysis_result.completed_at = timezone.now()
                    analysis_result.save(update_fields=['status', 'error_message', 'completed_at'])
                    
                    processing_results[component_type] = False
            
            # Update final request status
            with transaction.atomic():
                analysis_request.refresh_from_db()
                
                if successful_count == len(self.DEEP_ANALYSIS_COMPONENTS):
                    final_status = 'completed'
                elif successful_count > 0:
                    final_status = 'completed'  # Partial success still counts as completed
                else:
                    final_status = 'failed'
                
                analysis_request.status = final_status
                analysis_request.completed_at = timezone.now()
                analysis_request.save(update_fields=['status', 'completed_at'])
            
            # Calculate overall score from completed components
            self._calculate_overall_score(analysis_request)
            
            # Prepare result summary
            task_result = {
                'request_id': analysis_request_id,
                'status': final_status,
                'total_components': len(self.DEEP_ANALYSIS_COMPONENTS),
                'successful_components': successful_count,
                'failed_components': len(self.DEEP_ANALYSIS_COMPONENTS) - successful_count,
                'processing_results': processing_results,
                'duration_seconds': (
                    analysis_request.completed_at - analysis_request.started_at
                ).total_seconds() if analysis_request.completed_at and analysis_request.started_at else None
            }
            
            logger.info(f"Direct deep analysis completed for request {analysis_request_id}: "
                       f"{successful_count}/{len(self.DEEP_ANALYSIS_COMPONENTS)} components successful")
            
            return task_result
            
        except Exception as e:
            logger.error(f"Critical error in direct deep analysis for request {analysis_request_id}: {str(e)}", 
                        exc_info=True)
            
            # Update request status to failed
            try:
                analysis_request = AnalysisRequest.objects.get(id=analysis_request_id)
                analysis_request.status = 'failed'
                analysis_request.error_message = str(e)
                analysis_request.completed_at = timezone.now()
                analysis_request.save(update_fields=['status', 'error_message', 'completed_at'])
            except Exception as update_error:
                logger.error(f"Failed to update request status after error: {str(update_error)}")
            
            raise
    
    def _calculate_overall_score(self, analysis_request: AnalysisRequest):
        """Calculate overall score from completed component scores"""
        try:
            completed_results = analysis_request.results.filter(
                status='completed',
                score__isnull=False
            )
            
            if completed_results.exists():
                total_score = sum(result.score for result in completed_results)
                overall_score = total_score / completed_results.count()
                
                analysis_request.overall_score = overall_score
                analysis_request.save(update_fields=['overall_score'])
                
                logger.info(f"Calculated overall score: {overall_score:.2f} from {completed_results.count()} components")
            
        except Exception as e:
            logger.error(f"Error calculating overall score: {str(e)}")


def process_deep_analysis_direct(analysis_request_id: str) -> Dict:
    """
    Entry point function for direct deep analysis processing.
    Mirrors the essential analysis pattern.
    
    Args:
        analysis_request_id: UUID of the AnalysisRequest
        
    Returns:
        dict: Processing results summary
    """
    processor = DeepAnalysisDirectProcessor()
    return processor.process_deep_analysis_direct(analysis_request_id)