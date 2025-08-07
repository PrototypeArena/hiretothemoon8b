# ====================================================================
# DEEP ANALYSIS SERVICE - ISOLATED FROM ESSENTIAL ANALYSIS
# ====================================================================

import logging
from typing import Dict, List, Optional, Tuple
from django.conf import settings
from django.db import transaction
from django.utils import timezone

from ..models import AnalysisRequest, AnalysisResult, AnalysisType
from .orchestrator import DeepAnalysisOrchestrator
from .prompt_manager import DeepAnalysisPromptManager

logger = logging.getLogger('analysis.deep')


class DeepAnalysisService:
    """
    Service class for managing Employer Deep Analysis requests.
    
    Handles:
    - Creating deep analysis requests
    - Orchestrating 10 analysis components
    - Managing results aggregation
    - Complete isolation from essential analysis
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
        
    def create_deep_analysis_request(
        self, 
        user,
        job_description: str = None,
        job_description_id: str = None,
        resume_file=None,
        resume_text: str = None,
        resume_id: str = None,
        credit_reservation_id: str = None
    ) -> AnalysisRequest:
        """
        CRITICAL FIX: Create a new deep analysis request with support for both direct content and document ID workflows.
        
        Args:
            user: User creating the request
            job_description: Direct job description text
            job_description_id: UUID of uploaded job description document  
            resume_file: Direct resume file upload
            resume_text: Direct resume text content
            resume_id: UUID of uploaded resume document
            credit_reservation_id: Credit reservation ID
            
        Returns:
            AnalysisRequest: Master request with UUID for tracking all 10 analyses
        """
        logger.info(f"Creating deep analysis request for user {user.id}")
        
        with transaction.atomic():
            # CRITICAL FIX: Resolve document IDs to content if needed
            final_job_description = job_description
            final_resume_text = resume_text
            final_resume_file = resume_file
            
            # Resolve job description from document ID if needed
            if job_description_id and not job_description:
                try:
                    from ..models import Document
                    job_desc_doc = Document.objects.get(id=job_description_id, user=user, document_type='job_description')
                    final_job_description = job_desc_doc.content
                    logger.info(f"Resolved job description from document ID {job_description_id} (length: {len(final_job_description)} chars)")
                except Document.DoesNotExist:
                    logger.error(f"Job description document {job_description_id} not found for user {user.id}")
                    raise ValueError(f"Job description document {job_description_id} not found")
            
            # Resolve resume from document ID if needed  
            if resume_id and not resume_file and not resume_text:
                try:
                    # CRITICAL FIX: Handle both Document and AnalysisRequest IDs
                    # Frontend uploads create AnalysisRequest objects, not Document objects
                    resume_analysis = AnalysisRequest.objects.get(
                        id=resume_id, 
                        user=user, 
                        resume_pdf_data__isnull=False
                    )
                    # For PDFs, we'll use the binary data directly in the orchestrator
                    # Set a flag to indicate we have PDF data to process
                    final_resume_file = 'PDF_FROM_ANALYSIS_REQUEST'
                    logger.info(f"Resolved resume PDF from analysis request ID {resume_id} ({resume_analysis.resume_file_size} bytes)")
                except AnalysisRequest.DoesNotExist:
                    # Fallback: try Document model for backward compatibility
                    try:
                        from ..models import Document
                        resume_doc = Document.objects.get(id=resume_id, user=user, document_type='resume')
                        final_resume_text = resume_doc.content
                        logger.info(f"Resolved resume text from document ID {resume_id} (length: {len(final_resume_text)} chars)")
                    except Document.DoesNotExist:
                        logger.error(f"Resume document {resume_id} not found in either AnalysisRequest or Document for user {user.id}")
                        raise ValueError(f"Resume document {resume_id} not found")
            
            # Validate that we have required content
            if not final_job_description:
                raise ValueError("Job description content is required")
            
            if not final_resume_file and not final_resume_text:
                raise ValueError("Resume content is required (either file or text)")
            
            # CRITICAL FIX: If we're using PDF from AnalysisRequest, pass the resume_id for later resolution
            if final_resume_file == 'PDF_FROM_ANALYSIS_REQUEST':
                # We'll resolve this in the orchestrator using the passed resume_id
                pass
            
            # Create master analysis request
            analysis_request = AnalysisRequest.objects.create(
                user=user,
                analysis_level='deep',
                perspective='employer',
                job_description=final_job_description,
                resume_text=final_resume_text,
                credit_cost=10,  # Deep analysis costs 10 credits
                credit_reservation=credit_reservation_id,
                status='pending'
            )
            
            # Store resume file data if provided
            if final_resume_file and final_resume_file != 'PDF_FROM_ANALYSIS_REQUEST':
                analysis_request.save_resume_from_upload(final_resume_file)
                analysis_request.save()
            elif final_resume_file == 'PDF_FROM_ANALYSIS_REQUEST':
                # CRITICAL FIX: Copy PDF data from the existing AnalysisRequest
                source_analysis = AnalysisRequest.objects.get(id=resume_id, user=user)
                analysis_request.resume_pdf_data = source_analysis.resume_pdf_data
                analysis_request.resume_filename = source_analysis.resume_filename
                analysis_request.resume_file_size = source_analysis.resume_file_size
                analysis_request.resume_content_type = source_analysis.resume_content_type
                analysis_request.resume_uploaded_at = source_analysis.resume_uploaded_at
                analysis_request.save()
                logger.info(f"Copied PDF data from analysis request {resume_id} to deep analysis request {analysis_request.id}")
            
            # Create 10 analysis result records (one for each component)
            self._create_analysis_results(analysis_request)
            
            logger.info(f"Deep analysis request created: {analysis_request.id}")
            return analysis_request
    
    def _create_analysis_results(self, analysis_request: AnalysisRequest) -> List[AnalysisResult]:
        """
        Create 10 AnalysisResult records for the deep analysis components.
        """
        analysis_results = []
        
        # Get all deep analysis types
        deep_analysis_types = AnalysisType.objects.filter(
            analysis_level='deep',
            perspective='employer',
            is_active=True
        )
        
        for analysis_type in deep_analysis_types:
            analysis_result = AnalysisResult.objects.create(
                request=analysis_request,
                analysis_type=analysis_type,
                status='pending'
            )
            analysis_results.append(analysis_result)
            
        logger.info(f"Created {len(analysis_results)} analysis result records for request {analysis_request.id}")
        return analysis_results
    
    def get_deep_analysis_results(self, request_id: str) -> Dict:
        """
        FIXED: Retrieve analysis results including partial/failed components.
        
        Returns unified response with resilient handling of component failures.
        """
        try:
            analysis_request = AnalysisRequest.objects.get(
                id=request_id,
                analysis_level='deep'
            )
            
            # Get ALL analysis results (including failed ones)
            analysis_results = AnalysisResult.objects.filter(
                request=analysis_request
            ).select_related('analysis_type')
            
            results_by_component = {}
            completed_count = 0
            failed_count = 0
            overall_score = 0
            
            for result in analysis_results:
                component_type = result.analysis_type.component_type
                
                if result.status == 'completed' and result.result_data:
                    # Component succeeded - include full data
                    results_by_component[component_type] = {
                        'id': str(result.id),
                        'status': result.status,
                        'score': result.score,
                        'result_data': result.result_data,
                        'created_at': result.created_at.isoformat(),
                        'completed_at': result.completed_at.isoformat() if result.completed_at else None,
                        'error_message': None
                    }
                    completed_count += 1
                    if result.score:
                        overall_score += result.score
                else:
                    # Component failed - include placeholder with status
                    results_by_component[component_type] = {
                        'id': str(result.id),
                        'status': result.status,
                        'score': None,
                        'result_data': None,
                        'created_at': result.created_at.isoformat(),
                        'completed_at': result.completed_at.isoformat() if result.completed_at else None,
                        'error_message': result.error_message
                    }
                    failed_count += 1
            
            # Determine overall status
            if completed_count == len(self.DEEP_ANALYSIS_COMPONENTS):
                overall_status = 'completed'
            elif completed_count > 0:
                overall_status = 'partially_completed'
            else:
                overall_status = 'failed'
            
            # Calculate overall score from successful components only
            final_overall_score = overall_score / completed_count if completed_count > 0 else 0
            
            return {
                'id': str(analysis_request.id),
                'status': overall_status,
                'analysis_level': analysis_request.analysis_level,
                'perspective': analysis_request.perspective,
                'created_at': analysis_request.created_at.isoformat(),
                'completed_at': analysis_request.completed_at.isoformat() if analysis_request.completed_at else None,
                'overall_score': final_overall_score,
                'results': results_by_component,
                'metadata': {
                    'total_components': len(self.DEEP_ANALYSIS_COMPONENTS),
                    'completed_components': completed_count,
                    'failed_components': failed_count,
                    'progress': completed_count / len(self.DEEP_ANALYSIS_COMPONENTS),
                    'success_rate': completed_count / len(self.DEEP_ANALYSIS_COMPONENTS) * 100
                }
            }
            
        except AnalysisRequest.DoesNotExist:
            logger.error(f"Deep analysis request not found: {request_id}")
            raise ValueError(f"Deep analysis request {request_id} not found")
    
    def get_user_deep_analysis_history(self, user) -> List[Dict]:
        """
        Get user's deep analysis history.
        """
        analysis_requests = AnalysisRequest.objects.filter(
            user=user,
            analysis_level='deep'
        ).order_by('-created_at')
        
        history = []
        for request in analysis_requests:
            # Get component completion status
            total_results = request.results.count()
            completed_results = request.results.filter(status='completed').count()
            
            history.append({
                'id': str(request.id),
                'status': request.status,
                'created_at': request.created_at.isoformat(),
                'completed_at': request.completed_at.isoformat() if request.completed_at else None,
                'overall_score': request.overall_score,
                'progress': completed_results / total_results if total_results > 0 else 0,
                'component_count': total_results,
                'completed_components': completed_results
            })
            
        return history
    
    async def async_process_deep_analysis_async(self, request_id: str) -> str:
        """
        LIGHTNING FAST: Use parallel processing for all 10 components simultaneously.
        
        Performance improvement:
        - Sequential: 10 components × 30 seconds = 5 minutes 🐌
        - Parallel: 10 components × 30 seconds simultaneously = 30 seconds ⚡
        
        Returns:
            str: Task ID for tracking (parallel_processing for parallel mode)
        """
        logger.info(f"Using PARALLEL processing for deep analysis request {request_id}")
        
        # Import and use async parallel processor
        from .parallel_processor import AsyncParallelDeepAnalysisProcessor
        
        try:
            # Process immediately using async parallel processor
            processor = AsyncParallelDeepAnalysisProcessor()
            result = await processor.async_process_deep_analysis_parallel(request_id)
            
            logger.info(f"PARALLEL processing completed for {request_id}: "
                       f"{result['successful_components']}/{result['total_components']} components "
                       f"in {result.get('duration_seconds', 0):.1f} seconds")
            
            return 'parallel_processing'  # Indicate parallel processing
            
        except Exception as e:
            logger.error(f"Parallel processing failed for {request_id}: {str(e)}")
            
            # Mark request as failed
            AnalysisRequest.objects.filter(id=request_id).update(
                status='failed',
                error_message=str(e),
                completed_at=timezone.now()
            )
            
            raise