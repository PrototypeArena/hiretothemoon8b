# ====================================================================
# PARALLEL DEEP ANALYSIS PROCESSOR - LIGHTNING FAST ⚡
# Processes all 10 components simultaneously using ThreadPoolExecutor
# ====================================================================

import logging
import json
from typing import Dict, List, Optional, Tuple
import asyncio
import httpx
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from asgiref.sync import sync_to_async, async_to_sync
from django.utils import timezone
from django.db import transaction
from django.conf import settings

from ..models import AnalysisRequest, AnalysisResult, AnalysisType
from .orchestrator import DeepAnalysisOrchestrator
from .prompt_manager import DeepAnalysisPromptManager

logger = logging.getLogger('analysis.deep')


class AsyncParallelDeepAnalysisProcessor:
    """
    LIGHTNING FAST parallel processor for deep analysis.
    
    Processes all 10 components SIMULTANEOUSLY using ThreadPoolExecutor:
    - 10 Claude API calls in parallel
    - 30 seconds total instead of 5 minutes
    - All results linked to same UUID
    - Maintains data integrity
    """
    
    # 10 Deep Analysis Component Types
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
    
    def _get_analysis_timeout(self):
        """
        Get analysis timeout from Django settings with validation.
        
        Returns:
            int: Timeout in seconds (minimum 300, maximum 3600)
        """
        try:
            timeout = getattr(settings, 'ANALYSIS_SETTINGS', {}).get('ANALYSIS_TIMEOUT_SECONDS', 300)
            
            # Validate timeout value
            if not isinstance(timeout, (int, float)) or timeout <= 0:
                logger.warning(f"Invalid ANALYSIS_TIMEOUT_SECONDS value: {timeout}. Using default 300.")
                return 300
            
            # Clamp to reasonable bounds (5 minutes to 1 hour)
            timeout = max(300, min(3600, int(timeout)))
            
            logger.info(f"Using analysis timeout: {timeout} seconds")
            return timeout
            
        except Exception as e:
            logger.error(f"Error reading ANALYSIS_TIMEOUT_SECONDS setting: {e}. Using default 300.")
            return 300
    
    async def async_process_deep_analysis_parallel(self, analysis_request_id: str) -> Dict:
        """
        PARALLEL PROCESSING: Process all 10 components simultaneously.
        
        Args:
            analysis_request_id: UUID of the AnalysisRequest
            
        Returns:
            dict: Processing results summary
        """
        logger.info(f"Starting PARALLEL deep analysis processing for request {analysis_request_id}")
        
        try:
            # Get the analysis request with 10 analysis results
            analysis_request = await sync_to_async(AnalysisRequest.objects.get)(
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
            await sync_to_async(analysis_request.save)(update_fields=['status', 'started_at'])
            
            # Get all pending analysis results
            analysis_results = await sync_to_async(list)(analysis_request.results.filter(
                status='pending'
            ).select_related('analysis_type'))
            
            logger.info(f"Processing {len(analysis_results)} components IN PARALLEL")
            
            # ASYNC PARALLEL PROCESSING using asyncio
            results = {}
            successful_count = 0
            
            # Create async tasks for all 10 components
            tasks = []
            for analysis_result in analysis_results:
                component_type = analysis_result.analysis_type.component_type
                
                # Update component status to processing
                analysis_result.status = 'processing'
                analysis_result.started_at = timezone.now()
                await sync_to_async(analysis_result.save)(update_fields=['status', 'started_at'])
                
                # Create async task
                task = asyncio.create_task(
                    self._async_process_single_component_safe(
                        analysis_request,
                        analysis_result
                    )
                )
                tasks.append((task, component_type, analysis_result))
                
                logger.info(f"Created async task for {component_type}")
            
            # Wait for all tasks with timeout
            logger.info(f"Waiting for {len(tasks)} async API calls...")
            
            # Get dynamic timeout from settings
            analysis_timeout = self._get_analysis_timeout()
            logger.info(f"[TIMEOUT CONFIG] Using {analysis_timeout} seconds timeout for {len(tasks)} async API calls")
            
            try:
                # Wait for all tasks to complete
                task_results = await asyncio.wait_for(
                    asyncio.gather(*[task for task, _, _ in tasks], return_exceptions=True),
                    timeout=analysis_timeout
                )
                
                # Process results
                for i, (task, component_type, analysis_result) in enumerate(tasks):
                    result = task_results[i]
                    if isinstance(result, Exception):
                        logger.error(f"[ASYNC ERROR] {component_type}: {str(result)}")
                        results[component_type] = False
                    else:
                        results[component_type] = result
                        if result:
                            successful_count += 1
                            logger.info(f"[ASYNC SUCCESS] {component_type}: SUCCESS={result}")
                        else:
                            logger.error(f"[ASYNC FAILED] {component_type}: SUCCESS={result}")
                
                logger.info(f"[ASYNC COMPLETE] {successful_count}/{len(tasks)} tasks successful")
                
            except asyncio.TimeoutError:
                logger.error(f"[ASYNC TIMEOUT] Timeout after {analysis_timeout} seconds")
                # Process any completed tasks
                for i, (task, component_type, analysis_result) in enumerate(tasks):
                    if task.done():
                        try:
                            result = task.result()
                            results[component_type] = result
                            if result:
                                successful_count += 1
                        except Exception as e:
                            logger.error(f"[ASYNC TIMEOUT RECOVERY] {component_type}: {str(e)}")
                            results[component_type] = False
                    else:
                        results[component_type] = False
                        logger.error(f"[ASYNC TIMEOUT] {component_type} did not complete")
                
            
            # CRITICAL: COMPREHENSIVE DATABASE VERIFICATION
            logger.info(f"[DATABASE FINAL VERIFICATION] Starting verification of all stored results...")
            
            # Verify all 10 components were created and processed
            all_results = await sync_to_async(list)(analysis_request.results.all().select_related('analysis_type'))
            logger.info(f"[DATABASE VERIFY] Total AnalysisResult records: {len(all_results)}")
            
            # Check each component type
            expected_components = set(self.DEEP_ANALYSIS_COMPONENTS)
            found_components = set()
            completed_components = set()
            
            for result in all_results:
                component_type = result.analysis_type.component_type
                found_components.add(component_type)
                
                logger.info(f"[DATABASE VERIFY] {component_type} - Status: {result.status}, ID: {result.id}")
                
                if result.status == 'completed':
                    completed_components.add(component_type)
                    # Verify Gemini response is stored as parsed JSON
                    if isinstance(result.result_data, (dict, list)):
                        # Correct format: parsed JSON object/array
                        logger.info(f"[DATABASE VERIFY] {component_type} - JSON object stored correctly [OK]")
                        
                        # Check for unparsed fallback (when JSON parsing failed)
                        if isinstance(result.result_data, dict) and result.result_data.get('response_type') == 'unparsed_string':
                            logger.warning(f"[DATABASE WARNING] {component_type} - Stored as unparsed string due to JSON error: {result.result_data.get('parse_error')}")
                    elif isinstance(result.result_data, str):
                        # This shouldn't happen with the fix, but log if it does
                        logger.error(f"[DATABASE ERROR] {component_type} - String stored instead of parsed JSON (needs fix)")
                        logger.error(f"[DATABASE ERROR] {component_type} - String preview: {result.result_data[:100]}...")
                    else:
                        logger.error(f"[DATABASE ERROR] {component_type} - Unexpected type: {type(result.result_data)}")
                else:
                    logger.error(f"[DATABASE ERROR] {component_type} - Status not completed: {result.status}")
            
            # Check for missing components
            missing_components = expected_components - found_components
            if missing_components:
                logger.error(f"[DATABASE ERROR] Missing components: {missing_components}")
            else:
                logger.info(f"[DATABASE VERIFY] All 10 expected components found [OK]")
            
            # Summary
            logger.info(f"[DATABASE SUMMARY] Expected: {len(expected_components)}, Found: {len(found_components)}, Completed: {len(completed_components)}")
            
            # Update final request status  
            # Use sync_to_async for the entire transaction block
            final_status = await self._async_update_final_status(analysis_request, successful_count)
            
            # Calculate overall score from completed components
            await self._async_calculate_overall_score(analysis_request)
            
            # Prepare result summary
            task_result = {
                'request_id': analysis_request_id,
                'status': final_status,
                'total_components': len(self.DEEP_ANALYSIS_COMPONENTS),
                'successful_components': successful_count,
                'failed_components': len(self.DEEP_ANALYSIS_COMPONENTS) - successful_count,
                'processing_results': results,
                'duration_seconds': (
                    analysis_request.completed_at - analysis_request.started_at
                ).total_seconds() if analysis_request.completed_at and analysis_request.started_at else None
            }
            
            logger.info(f"PARALLEL deep analysis completed for request {analysis_request_id}: "
                       f"{successful_count}/{len(self.DEEP_ANALYSIS_COMPONENTS)} components successful "
                       f"in {task_result.get('duration_seconds', 0):.1f} seconds")
            
            return task_result
            
        except Exception as e:
            logger.error(f"Critical error in parallel deep analysis for request {analysis_request_id}: {str(e)}", 
                        exc_info=True)
            
            # Update request status to failed
            try:
                analysis_request = await sync_to_async(AnalysisRequest.objects.get)(id=analysis_request_id)
                analysis_request.status = 'failed'
                analysis_request.error_message = str(e)
                analysis_request.completed_at = timezone.now()
                await sync_to_async(analysis_request.save)(update_fields=['status', 'error_message', 'completed_at'])
            except Exception as update_error:
                logger.error(f"Failed to update request status after error: {str(update_error)}")
            
            raise
    
    async def _async_process_single_component_safe(self, analysis_request: AnalysisRequest, analysis_result: AnalysisResult) -> bool:
        """
        Thread-safe wrapper for processing a single component.
        
        This method is called in parallel threads, so it must be thread-safe.
        """
        component_type = analysis_result.analysis_type.component_type
        start_time = timezone.now()
        
        try:
            logger.info(f"[THREAD START] Starting parallel processing for {component_type}")
            
            logger.info(f"[THREAD CALL] {component_type} - About to call orchestrator._process_single_analysis")
            
            # Use orchestrator's single analysis processing
            # The orchestrator handles all the Gemini API interaction
            success = await self.orchestrator._async_process_single_analysis(analysis_request, analysis_result)
            
            logger.info(f"[THREAD RETURN] {component_type} - orchestrator._process_single_analysis returned: {success}")
            
            elapsed = (timezone.now() - start_time).total_seconds()
            logger.info(f"[THREAD END] Finished parallel processing for {component_type}: SUCCESS={success} (took {elapsed:.1f}s)")
            
            # CRITICAL: Verify the database was updated correctly
            logger.info(f"[THREAD REFRESH] {component_type} - About to refresh from database")
            await sync_to_async(analysis_result.refresh_from_db)()
            logger.info(f"[THREAD VERIFY] {component_type} final DB status: {analysis_result.status}")
            
            # CRITICAL: Additional verification
            if success and analysis_result.status != 'completed':
                logger.error(f"[THREAD MISMATCH] {component_type} - SUCCESS={success} but DB status={analysis_result.status}")
                return False
            
            if not success and analysis_result.status not in ['failed', 'completed']:
                logger.error(f"[THREAD MISMATCH] {component_type} - SUCCESS={success} but DB status={analysis_result.status}")
            
            logger.info(f"[THREAD FINAL] {component_type} - About to return success={success}")
            return success
            
        except Exception as e:
            elapsed = (timezone.now() - start_time).total_seconds()
            logger.error(f"[THREAD ERROR] Error in parallel component processing {component_type} after {elapsed:.1f}s: {str(e)}", exc_info=True)
            
            # Ensure error is recorded in database
            try:
                analysis_result.status = 'failed'
                analysis_result.error_message = str(e)
                analysis_result.completed_at = timezone.now()
                await sync_to_async(analysis_result.save)(update_fields=['status', 'error_message', 'completed_at'])
            except Exception as save_error:
                logger.error(f"[ASYNC ERROR] Failed to save error state for {component_type}: {save_error}")
            
            return False
    
    async def _async_update_final_status(self, analysis_request: AnalysisRequest, successful_count: int) -> str:
        """Update final analysis request status with proper async transaction handling"""
        
        @sync_to_async
        def _sync_update_status():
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
                
                logger.info(f"[DATABASE VERIFY] AnalysisRequest final status: {final_status}")
                return final_status
        
        return await _sync_update_status()
    
    async def _async_calculate_overall_score(self, analysis_request: AnalysisRequest):
        """Calculate overall score from completed component scores"""
        try:
            completed_results = await sync_to_async(list)(analysis_request.results.filter(
                status='completed',
                score__isnull=False
            ))
            
            if completed_results:
                total_score = sum(result.score for result in completed_results)
                overall_score = total_score / len(completed_results)
                
                analysis_request.overall_score = overall_score
                await sync_to_async(analysis_request.save)(update_fields=['overall_score'])
                
                logger.info(f"Calculated overall score: {overall_score:.2f} from {len(completed_results)} components")
            
        except Exception as e:
            logger.error(f"Error calculating overall score: {str(e)}")


def process_deep_analysis_parallel(analysis_request_id: str) -> Dict:
    """
    Entry point function for PARALLEL deep analysis processing.
    
    Args:
        analysis_request_id: UUID of the AnalysisRequest
        
    Returns:
        dict: Processing results summary
    """
    processor = AsyncParallelDeepAnalysisProcessor()
    try:
        return async_to_sync(processor.async_process_deep_analysis_parallel)(analysis_request_id)
    finally:
        # Clean up orchestrator's thread pool
        processor.orchestrator.cleanup()