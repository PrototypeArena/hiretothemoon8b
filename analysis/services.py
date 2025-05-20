import logging
import uuid
from django.db import transaction
from django.utils import timezone
from django.conf import settings
from django.shortcuts import get_object_or_404

from credits.services import CreditService
from .models import AnalysisRequest, AnalysisResult, AnalysisType, Document
from .file_processing.services import process_resume_file, process_job_description, DocumentProcessingError

logger = logging.getLogger(__name__)


class AnalysisError(Exception):
    """Exception raised for errors in the analysis process."""
    pass


class AnalysisService:
    """
    Service class for handling analysis operations.
    Provides methods for creating, queuing, and retrieving analyses.
    """
    
    @staticmethod
    def get_credit_cost(analysis_level):
        """
        Get the credit cost for an analysis level.
        
        Args:
            analysis_level: The analysis level ('essential' or 'deep')
            
        Returns:
            int: The credit cost for the analysis
        """
        if analysis_level == 'essential':
            return 1
        elif analysis_level == 'deep':
            return 5
        else:
            raise ValueError(f"Invalid analysis level: {analysis_level}")
    
    @staticmethod
    def get_user_perspective(user):
        """
        Determine the analysis perspective based on user type.
        
        Args:
            user: The user requesting the analysis
            
        Returns:
            str: The perspective to use ('candidate', 'employer', or 'both')
        """
        if user.profile_type == 'Candidate':
            return 'candidate'
        elif user.profile_type == 'Employer':
            return 'employer'
        elif user.profile_type == 'Premium':
            return 'both'  # Premium users can choose either perspective, default to both
        else:
            raise ValueError(f"Invalid user profile type: {user.profile_type}")
    
    @staticmethod
    def get_or_process_resume(user, resume_id=None, resume_file=None, save_for_future=False):
        """
        Get or process a resume for analysis.
        
        Args:
            user: The user requesting the analysis
            resume_id: Optional UUID of a previously uploaded resume
            resume_file: Optional resume file to process
            save_for_future: Whether to save the document for future use
            
        Returns:
            tuple: (resume_document, resume_text)
            
        Raises:
            AnalysisError: If resume processing fails
        """
        try:
            if resume_id:
                # Get existing resume document
                resume = get_object_or_404(Document, id=resume_id, user=user, document_type='resume')
                return resume, resume.content
            
            elif resume_file:
                # Process new resume file
                return process_resume_file(
                    file=resume_file,
                    user=user,
                    save_for_future=save_for_future
                )
            
            else:
                raise AnalysisError("No resume provided")
                
        except DocumentProcessingError as e:
            raise AnalysisError(f"Resume processing error: {str(e)}")
        
        except Exception as e:
            logger.error(f"Error getting or processing resume: {str(e)}", exc_info=True)
            raise AnalysisError(f"Resume processing failed: {str(e)}")
    
    @staticmethod
    def get_or_process_job_description(user, jd_id=None, jd_text=None, save_for_future=False):
        """
        Get or process a job description for analysis.
        
        Args:
            user: The user requesting the analysis
            jd_id: Optional UUID of a previously submitted job description
            jd_text: Optional job description text to process
            save_for_future: Whether to save the document for future use
            
        Returns:
            tuple: (jd_document, jd_text)
            
        Raises:
            AnalysisError: If job description processing fails
        """
        try:
            if jd_id:
                # Get existing job description document
                jd = get_object_or_404(Document, id=jd_id, user=user, document_type='job_description')
                return jd, jd.content
            
            elif jd_text:
                # Process new job description text
                return process_job_description(
                    text=jd_text,
                    user=user,
                    save_for_future=save_for_future
                )
            
            else:
                raise AnalysisError("No job description provided")
                
        except DocumentProcessingError as e:
            raise AnalysisError(f"Job description processing error: {str(e)}")
        
        except Exception as e:
            logger.error(f"Error getting or processing job description: {str(e)}", exc_info=True)
            raise AnalysisError(f"Job description processing failed: {str(e)}")
    
    @classmethod
    def create_analysis_request(cls, user, analysis_level, resume_id=None, resume_file=None, 
                               job_description_id=None, job_description_text=None, save_documents=False):
        """
        Create a new analysis request.
        
        Args:
            user: The user requesting the analysis
            analysis_level: The analysis level ('essential' or 'deep')
            resume_id: Optional UUID of a previously uploaded resume
            resume_file: Optional resume file to process
            job_description_id: Optional UUID of a previously submitted job description
            job_description_text: Optional job description text to process
            save_documents: Whether to save the documents for future use
            
        Returns:
            AnalysisRequest: The created analysis request
            
        Raises:
            AnalysisError: If analysis creation fails
        """
        try:
            # Determine user perspective
            perspective = cls.get_user_perspective(user)
            
            # Get credit cost
            credit_cost = cls.get_credit_cost(analysis_level)
            
            # First try to reserve credits - this will fail if user doesn't have enough
            reservation = CreditService.reserve_credits(
                user=user,
                amount=credit_cost,
                analysis_type=analysis_level,
                description=f"{analysis_level.capitalize()} analysis ({perspective} perspective)"
            )
            
            try:
                # Process resume
                resume_doc, resume_text = cls.get_or_process_resume(
                    user=user,
                    resume_id=resume_id,
                    resume_file=resume_file,
                    save_for_future=save_documents
                )
                
                # Process job description
                jd_doc, jd_text = cls.get_or_process_job_description(
                    user=user,
                    jd_id=job_description_id,
                    jd_text=job_description_text,
                    save_for_future=save_documents
                )
                
                # Create analysis request
                with transaction.atomic():
                    analysis_request = AnalysisRequest.objects.create(
                        user=user,
                        analysis_level=analysis_level,
                        perspective=perspective,
                        status='pending',
                        resume_text=resume_text,
                        job_description=jd_text,
                        resume_file=resume_doc.file if resume_doc.file else None,
                        credit_cost=credit_cost,
                        credit_reservation=reservation.id
                    )
                    
                    # For deep analysis, create result records for each component
                    if analysis_level == 'deep':
                        # Get analysis types for the user's perspective
                        if perspective == 'both':
                            # Premium users can choose, default to both
                            analysis_types = AnalysisType.objects.filter(
                                analysis_level='deep',
                                is_active=True
                            )
                        else:
                            # Filter by user perspective
                            analysis_types = AnalysisType.objects.filter(
                                analysis_level='deep',
                                perspective__in=[perspective, 'both'],
                                is_active=True
                            )
                        
                        # Create result records
                        for analysis_type in analysis_types:
                            AnalysisResult.objects.create(
                                request=analysis_request,
                                analysis_type=analysis_type,
                                status='pending'
                            )
                    
                    # For essential analysis, create a single result record for the profile component
                    else:
                        # Get the essential analysis type for the profile component
                        try:
                            analysis_type = AnalysisType.objects.get(
                                analysis_level='essential',
                                component_type='profile',
                                perspective__in=[perspective, 'both'],
                                is_active=True
                            )
                            
                            AnalysisResult.objects.create(
                                request=analysis_request,
                                analysis_type=analysis_type,
                                status='pending'
                            )
                        except AnalysisType.DoesNotExist:
                            raise AnalysisError(f"No essential analysis type found for {perspective} perspective")
                
                # Update credit reservation with analysis ID
                CreditService.reserve_credits(
                    reservation_id=reservation.id,
                    analysis_id=analysis_request.id
                )
                
                # Start the appropriate Celery task
                from analysis.tasks import process_essential_analysis, process_deep_analysis
                
                if analysis_level == 'essential':
                    # Start essential analysis task
                    task = process_essential_analysis.delay(str(analysis_request.id))
                    
                    # Save task ID
                    analysis_request.task_id = task.id
                    analysis_request.save(update_fields=['task_id'])
                    
                    logger.info(f"Started essential analysis task {task.id} for analysis {analysis_request.id}")
                else:
                    # Start deep analysis task
                    task = process_deep_analysis.delay(str(analysis_request.id))
                    
                    # Save task ID
                    analysis_request.task_id = task.id
                    analysis_request.save(update_fields=['task_id'])
                    
                    logger.info(f"Started deep analysis task {task.id} for analysis {analysis_request.id}")
                
                # Return the created analysis request
                return analysis_request
            
            except Exception as e:
                # If anything fails, refund the credits
                CreditService.refund_reservation(reservation.id, reason=f"Analysis creation failed: {str(e)}")
                raise
        
        except Exception as e:
            logger.error(f"Error creating analysis request: {str(e)}", exc_info=True)
            if isinstance(e, AnalysisError):
                raise
            raise AnalysisError(f"Failed to create analysis: {str(e)}")
    
    @staticmethod
    def get_analysis_request(user, analysis_id):
        """
        Get an analysis request by ID.
        
        Args:
            user: The user requesting the analysis
            analysis_id: UUID of the analysis request
            
        Returns:
            AnalysisRequest: The analysis request
            
        Raises:
            AnalysisError: If analysis request not found or user doesn't have permission
        """
        try:
            return get_object_or_404(AnalysisRequest, id=analysis_id, user=user)
        except Exception as e:
            logger.error(f"Error getting analysis request: {str(e)}")
            raise AnalysisError(f"Analysis not found or access denied: {str(e)}")
    
    @staticmethod
    def get_user_analyses(user, limit=10, offset=0, filters=None, ordering=None):
        """
        Get a list of analyses for a user.
        
        Args:
            user: The user requesting the analyses
            limit: Maximum number of analyses to return
            offset: Offset for pagination
            filters: Optional dictionary of filters
            ordering: Optional field to order by (prefix with '-' for descending)
            
        Returns:
            QuerySet: The filtered analysis requests
        """
        query = AnalysisRequest.objects.filter(user=user)
        
        if filters:
            # Basic filters
            if 'analysis_level' in filters:
                query = query.filter(analysis_level=filters['analysis_level'])
                
            if 'perspective' in filters:
                query = query.filter(perspective=filters['perspective'])
                
            if 'status' in filters:
                query = query.filter(status=filters['status'])
            
            # Date range filters    
            if 'date_from' in filters:
                query = query.filter(created_at__gte=filters['date_from'])
                
            if 'date_to' in filters:
                query = query.filter(created_at__lte=filters['date_to'])
                
            # Completed date range filters
            if 'completed_from' in filters:
                query = query.filter(completed_at__gte=filters['completed_from'])
                
            if 'completed_to' in filters:
                query = query.filter(completed_at__lte=filters['completed_to'])
                
            # Score range filters
            if 'min_score' in filters:
                query = query.filter(overall_score__gte=filters['min_score'])
                
            if 'max_score' in filters:
                query = query.filter(overall_score__lte=filters['max_score'])
                
            # Component filters - for deep analyses only
            if 'component' in filters:
                # Filter analyses that have results with the specified component type
                query = query.filter(
                    results__analysis_type__component_type=filters['component']
                ).distinct()
                
            # Search text in job description or summary
            if 'search' in filters and filters['search']:
                search_term = filters['search']
                query = query.filter(
                    job_description__icontains=search_term
                ).distinct()
        
        # Apply ordering
        if ordering:
            query = query.order_by(ordering)
        else:
            # Default ordering is by creation date, newest first
            query = query.order_by('-created_at')
        
        # Get total count before pagination
        total_count = query.count()
        
        # Apply pagination
        paginated_query = query[offset:offset+limit]
        
        return paginated_query, total_count