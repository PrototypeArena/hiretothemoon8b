# ====================================================================
# FILE: analysis/views.py
# DATABASE-ONLY STORAGE: ESSENTIAL ANALYSIS ONLY, NO SAVED DOCUMENTS
# ====================================================================

import logging
from rest_framework import viewsets, permissions, status, mixins, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from django.conf import settings
from django.db import transaction
from django.db.models import Q
from django_filters.rest_framework import DjangoFilterBackend

from .models import AnalysisType, AnalysisRequest, AnalysisResult
from .serializers import (
    AnalysisTypeSerializer,
    AnalysisRequestSerializer,
    AnalysisRequestListSerializer,
    AnalysisResultSerializer,
    AnalysisRequestCreateSerializer
)
from .permissions import (
    CanViewCandidateAnalysis,
    CanViewEmployerAnalysis,
    IsAnalysisOwner
)
from .file_processing.services import (
    process_resume_file_database_storage,
    process_job_description_database_storage,
    get_analysis_history,
    delete_analysis_request,
    DocumentProcessingError
)

logger = logging.getLogger(__name__)

# ====================================================================
# DATABASE-ONLY STORAGE: NO MORE DOCUMENT UPLOADS OR SAVED DOCUMENTS
# All file processing now happens directly in AnalysisRequestViewSet
# ====================================================================


class DocumentCompatibilityViewSet(viewsets.GenericViewSet):
    """
    FRONTEND COMPATIBILITY: Recreates ALL expected document endpoints.
    Uses database-only storage but maintains API contract for multiple frontends.
    """
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = (MultiPartParser, FormParser, JSONParser)
    
    # CRITICAL FIX: Add queryset for router registration to work properly
    queryset = AnalysisRequest.objects.all()
    
    def get_queryset(self):
        """
        Override to filter by user for security.
        Users can only access their own documents.
        """
        queryset = AnalysisRequest.objects.filter(user=self.request.user)
        logger.info(f"DocumentCompatibilityViewSet.get_queryset() - User {self.request.user.id} has {queryset.count()} analysis requests")
        return queryset

    @action(detail=False, methods=['get'], url_path='job-descriptions')
    def saved_job_descriptions(self, request):
        """
        FRONTEND COMPATIBILITY: Return user's analysis history as "saved job descriptions".
        Frontends expect this endpoint to exist and return a list.
        """
        logger.info(f"Frontend accessing job descriptions for user {request.user.id}")
        
        # Get user's analysis history and format as "saved documents"
        analyses = AnalysisRequest.objects.filter(
            user=request.user,
            analysis_level='essential'
        ).order_by('-created_at')[:10]
        
        # Format as document-like objects for frontend compatibility
        results = []
        for analysis in analyses:
            if analysis.job_description:
                results.append({
                    'id': str(analysis.id),
                    'title': f"Job Description {analysis.created_at.strftime('%Y-%m-%d %H:%M')}",
                    'document_type': 'job_description',
                    'content': analysis.job_description[:200] + '...' if len(analysis.job_description) > 200 else analysis.job_description,
                    'created_at': analysis.created_at.isoformat(),
                    'word_count': len(analysis.job_description.split()) if analysis.job_description else 0,
                    'file_name': None,
                    'file_url': None
                })
        
        return Response({
            'results': results,
            'count': len(results)
        })

    @action(detail=False, methods=['get'], url_path='resumes')
    def saved_resumes(self, request):
        """
        FRONTEND COMPATIBILITY: Return user's analysis history as "saved resumes".
        Frontends expect this endpoint to exist and return a list.
        """
        logger.info(f"Frontend accessing resumes for user {request.user.id}")
        
        # Get user's analysis history and format as "saved documents"
        analyses = AnalysisRequest.objects.filter(
            user=request.user,
            analysis_level='essential',
            resume_pdf_data__isnull=False
        ).order_by('-created_at')[:10]
        
        # Format as document-like objects for frontend compatibility
        results = []
        for analysis in analyses:
            results.append({
                'id': str(analysis.id),
                'title': analysis.resume_filename or f"Resume {analysis.created_at.strftime('%Y-%m-%d %H:%M')}",
                'document_type': 'resume',
                'content': '[PDF document - binary data stored in database]',
                'created_at': analysis.created_at.isoformat(),
                'file_name': analysis.resume_filename,
                'file_size': analysis.resume_file_size,
                'file_url': None  # No file URL in database-only storage
            })
        
        return Response({
            'results': results,
            'count': len(results)
        })

    @action(detail=False, methods=['post'], url_path='resume')
    def upload_resume(self, request):
        """
        FRONTEND COMPATIBILITY: Handle resume uploads and return document-like response.
        Creates analysis request in database but returns as if it were a document.
        """
        logger.info(f"Frontend uploading resume for user {request.user.id}")
        
        try:
            file = request.FILES.get('file')
            if not file:
                return Response({'error': 'No file provided'}, status=status.HTTP_400_BAD_REQUEST)
            
            # Create a temporary analysis request to store the resume
            with transaction.atomic():
                analysis_request = AnalysisRequest.objects.create(
                    user=request.user,
                    analysis_level='essential',
                    perspective='candidate',  # Default perspective
                    status='draft',  # Mark as draft until job description is added
                    credit_cost=1
                )
                
                # Store resume in database
                process_resume_file_database_storage(file, analysis_request)
                
                # Store additional metadata for tracking
                analysis_request.resume_ready = True
                analysis_request.save()
                
                # Return document-like response for frontend compatibility
                return Response({
                    'id': str(analysis_request.id),
                    'title': analysis_request.resume_filename or file.name,
                    'document_type': 'resume',
                    'content': '[PDF document - stored in database]',
                    'file_name': analysis_request.resume_filename,
                    'file_size': analysis_request.resume_file_size,
                    'content_type': analysis_request.resume_content_type,
                    'created_at': analysis_request.created_at.isoformat(),
                    'file_url': None  # No file URL in database-only storage
                }, status=status.HTTP_201_CREATED)
                
        except Exception as e:
            logger.error(f"Error uploading resume: {str(e)}", exc_info=True)
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    @action(detail=False, methods=['post'], url_path='job-description')
    def upload_job_description(self, request):
        """
        FRONTEND COMPATIBILITY: Handle job description uploads and return document-like response.
        Creates analysis request in database but returns as if it were a document.
        """
        logger.info(f"Frontend uploading job description for user {request.user.id}")
        
        try:
            text = request.data.get('text')
            if not text:
                return Response({'error': 'No text provided'}, status=status.HTTP_400_BAD_REQUEST)
            
            # Create a temporary analysis request to store the job description
            with transaction.atomic():
                analysis_request = AnalysisRequest.objects.create(
                    user=request.user,
                    analysis_level='essential',
                    perspective='candidate',  # Default perspective
                    status='draft',  # Mark as draft until resume is added
                    credit_cost=1
                )
                
                # Store job description in database
                process_job_description_database_storage(text, analysis_request)
                
                # Store additional metadata for tracking
                analysis_request.job_description_ready = True
                analysis_request.save()
                
                # Return document-like response for frontend compatibility
                return Response({
                    'id': str(analysis_request.id),
                    'title': f"Job Description {analysis_request.created_at.strftime('%Y-%m-%d %H:%M')}",
                    'document_type': 'job_description',
                    'content': text[:200] + '...' if len(text) > 200 else text,
                    'word_count': len(text.split()),
                    'created_at': analysis_request.created_at.isoformat(),
                    'metadata': {
                        'char_count': len(text),
                        'word_count': len(text.split())
                    }
                }, status=status.HTTP_201_CREATED)
                
        except Exception as e:
            logger.error(f"Error uploading job description: {str(e)}", exc_info=True)
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)

    def retrieve(self, request, pk=None):
        """
        CRITICAL MISSING ENDPOINT: Retrieve individual document by ID.
        Frontend calls GET /api/v1/analysis/documents/{id}/ to fetch document content.
        """
        logger.info(f"Frontend retrieving document {pk} for user {request.user.id}")
        
        # Use get_object to leverage DRF's built-in 404 handling
        analysis_request = self.get_object()
        
        # Determine document type and return appropriate content
        if analysis_request.resume_pdf_data and analysis_request.resume_filename:
            # This is a resume document
            return Response({
                'id': str(analysis_request.id),
                'title': analysis_request.resume_filename,
                'document_type': 'resume',
                'content': '[PDF document - binary data stored in database]',
                'file_name': analysis_request.resume_filename,
                'file_size': analysis_request.resume_file_size,
                'content_type': analysis_request.resume_content_type,
                'created_at': analysis_request.created_at.isoformat(),
                'file_url': None  # No file URL in database-only storage
            })
            
        elif analysis_request.job_description:
            # This is a job description document
            logger.info(f"Returning job description content: {len(analysis_request.job_description)} characters")
            return Response({
                'id': str(analysis_request.id),
                'title': f"Job Description {analysis_request.created_at.strftime('%Y-%m-%d %H:%M')}",
                'document_type': 'job_description',
                'content': analysis_request.job_description,  # Return FULL content for deep analysis
                'word_count': len(analysis_request.job_description.split()),
                'created_at': analysis_request.created_at.isoformat(),
                'metadata': {
                    'char_count': len(analysis_request.job_description),
                    'word_count': len(analysis_request.job_description.split())
                }
            })
        else:
            # Document exists but has no content
            logger.warning(f"Document {pk} found but has no content")
            return Response({'error': 'Document found but has no content'}, 
                          status=status.HTTP_204_NO_CONTENT)


class AnalysisTypeViewSet(mixins.ListModelMixin,
                          mixins.RetrieveModelMixin,
                          viewsets.GenericViewSet):
    """
    API endpoint for listing and retrieving analysis types.
    ESSENTIAL ANALYSIS ONLY - Deep analysis removed.
    """
    serializer_class = AnalysisTypeSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        """
        Filter analysis types based on user profile type.
        ONLY ESSENTIAL ANALYSIS ALLOWED.
        """
        user = self.request.user

        # Determine the perspective(s) the user can access
        if user.profile_type == 'Candidate':
            perspectives = ['candidate', 'both']
        elif user.profile_type == 'Employer':
            perspectives = ['employer', 'both']
        elif user.profile_type == 'Premium':
            perspectives = ['candidate', 'employer', 'both']
        else:
            return AnalysisType.objects.none()

        # Filter by perspective, active status, AND ESSENTIAL ANALYSIS ONLY
        return AnalysisType.objects.filter(
            perspective__in=perspectives,
            analysis_level='essential',  # ONLY ESSENTIAL ANALYSIS
            is_active=True
        ).order_by('name')


class AnalysisRequestViewSet(mixins.CreateModelMixin,
                             mixins.RetrieveModelMixin,
                             mixins.ListModelMixin,
                             viewsets.GenericViewSet):
    """
    API endpoint for creating, retrieving, and listing analysis requests.
    ESSENTIAL ANALYSIS ONLY - Deep analysis removed.
    """
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = (MultiPartParser, FormParser, JSONParser)
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['perspective', 'status']  # Removed analysis_level filter
    ordering_fields = ['created_at', 'completed_at']
    ordering = ['-created_at']

    def get_serializer_class(self):
        """
        Return the appropriate serializer based on the action.
        """
        if self.action == 'create':
            return AnalysisRequestCreateSerializer
        elif self.action == 'list':
            return AnalysisRequestListSerializer
        return AnalysisRequestSerializer

    def get_queryset(self):
        """
        Return analysis requests for the current user.
        ESSENTIAL ANALYSIS ONLY.
        """
        user = self.request.user

        # Filter by user AND ESSENTIAL ANALYSIS ONLY
        queryset = AnalysisRequest.objects.filter(user=user, analysis_level='essential')

        # Additional filtering based on user type (perspective)
        if hasattr(user, 'profile') and user.profile.profile_type == 'Candidate':
            queryset = queryset.filter(perspective='candidate')
        elif hasattr(user, 'profile') and user.profile.profile_type == 'Employer':
            queryset = queryset.filter(perspective='employer')
        # Premium users can see all perspectives

        return queryset

    def get_permissions(self):
        """
        Get the permissions that the request should be checked against.
        """
        if self.action == 'create':
            return [permissions.IsAuthenticated()]

        if self.action in ['retrieve', 'list']:
            return [permissions.IsAuthenticated(), IsAnalysisOwner()]

        return [permissions.IsAuthenticated()]

    def create(self, request, *args, **kwargs):
        """
        FRONTEND COMPATIBILITY: Create analysis supporting BOTH old and new workflows.
        - NEW WORKFLOW: Direct file + text upload
        - OLD WORKFLOW: Document IDs from previous uploads
        """
        logger.info(f" ANALYSIS REQUEST RECEIVED! Backend is processing...")
        logger.info(f"ANALYSIS REQUEST CREATE CALLED - User: {request.user.id}")
        logger.info(f"REQUEST METHOD: {request.method}")
        logger.info(f"REQUEST DATA: {request.data}")
        logger.info(f"REQUEST FILES: {request.FILES}")
        logger.info(f"CONTENT TYPE: {request.content_type}")
        
        serializer = self.get_serializer(data=request.data)

        if serializer.is_valid():
            try:
                # Get serializer data
                analysis_level = serializer.validated_data['analysis_level']

                # ENFORCE ESSENTIAL ANALYSIS ONLY
                if analysis_level != 'essential':
                    return Response(
                        {'error': 'Only essential analysis is currently supported'},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                # Extract workflow inputs
                resume_file = serializer.validated_data.get('resume_file')
                job_description_text = serializer.validated_data.get('job_description_text')
                resume_id = serializer.validated_data.get('resume_id')
                job_description_id = serializer.validated_data.get('job_description_id')

                # Determine workflow type
                is_new_workflow = resume_file and job_description_text
                is_old_workflow = resume_id and job_description_id

                # Determine user perspective
                user_type = request.user.profile_type
                if user_type == 'Candidate':
                    perspective = 'candidate'
                elif user_type == 'Employer':
                    perspective = 'employer'
                elif user_type == 'Premium':
                    # Premium users can choose perspective, default to candidate
                    perspective = request.data.get('perspective', 'candidate')
                else:
                    return Response(
                        {'error': 'Invalid user type for analysis'},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                with transaction.atomic():
                    if is_new_workflow:
                        # NEW WORKFLOW: Create fresh analysis request
                        analysis_request = AnalysisRequest.objects.create(
                            user=request.user,
                            analysis_level=analysis_level,
                            perspective=perspective,
                            status='pending',
                            credit_cost=1
                        )

                        # Store new uploads in database
                        process_resume_file_database_storage(resume_file, analysis_request)
                        process_job_description_database_storage(job_description_text, analysis_request)
                        analysis_request.save()

                        logger.info(f"NEW WORKFLOW: Created analysis request {analysis_request.id} with direct uploads")

                    elif is_old_workflow:
                        # OLD WORKFLOW: Find existing draft analysis requests and merge/create
                        try:
                            # Try to find the resume analysis request
                            resume_analysis = AnalysisRequest.objects.get(
                                id=resume_id,
                                user=request.user,
                                status='draft'
                            )
                            
                            # Try to find the job description analysis request
                            jd_analysis = AnalysisRequest.objects.get(
                                id=job_description_id,
                                user=request.user,
                                status='draft'
                            )

                            # Use resume analysis as base and merge job description
                            analysis_request = resume_analysis
                            analysis_request.job_description = jd_analysis.job_description
                            analysis_request.perspective = perspective
                            analysis_request.status = 'pending'
                            analysis_request.save()

                            # Delete the separate job description analysis request
                            jd_analysis.delete()

                            logger.info(f"OLD WORKFLOW: Merged analysis requests into {analysis_request.id}")
                            logger.info(f"Analysis request ready - Resume: {bool(analysis_request.resume_pdf_data)}, Job Description: {bool(analysis_request.job_description)}")

                        except AnalysisRequest.DoesNotExist:
                            return Response(
                                {'error': 'One or more document IDs not found or not in draft status'},
                                status=status.HTTP_400_BAD_REQUEST
                            )

                    # START ANALYSIS PROCESSING
                    logger.info(f" INITIATING GEMINI API ANALYSIS for ID: {analysis_request.id}")
                    from .essential.service import EssentialAnalysisService
                    analysis_request = EssentialAnalysisService.create_and_process_analysis_database_storage(
                        analysis_request=analysis_request
                    )
                    logger.info(f" ANALYSIS PROCESSING COMPLETED for ID: {analysis_request.id}")

                # Return response
                response_serializer = AnalysisRequestSerializer(analysis_request)
                data = response_serializer.data

                data['analysis_url'] = request.build_absolute_uri(
                    f"/api/v1/analysis/request/{analysis_request.id}/"
                )

                workflow_type = "NEW WORKFLOW" if is_new_workflow else "OLD WORKFLOW"
                logger.info(f"{workflow_type}: Created essential analysis request with ID: {analysis_request.id}")

                return Response(data, status=status.HTTP_201_CREATED)

            except Exception as e:
                logger.error(f"Error creating essential analysis request: {str(e)}", exc_info=True)
                return Response(
                    {'error': 'An unexpected error occurred while creating the analysis.'},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )

        logger.error(f"SERIALIZER VALIDATION FAILED:")
        logger.error(f"ERRORS: {serializer.errors}")
        logger.error(f"REQUEST DATA WAS: {request.data}")
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def retrieve(self, request, *args, **kwargs):
        """
        Retrieve a specific analysis request with results.
        """
        try:
            logger.info(f"Retrieving analysis request with ID: {kwargs.get('pk')}")

            # Check if the ID is valid
            if kwargs.get('pk') in ['NaN', 'null', 'undefined']:
                logger.warning(f"Invalid analysis ID received: {kwargs.get('pk')}")
                return Response(
                    {'error': 'Invalid analysis ID provided.'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Get the analysis request
            try:
                instance = AnalysisRequest.objects.get(
                    id=kwargs.get('pk'),
                    user=request.user,
                    analysis_level='essential'  # ESSENTIAL ONLY
                )
            except AnalysisRequest.DoesNotExist:
                return Response(
                    {'error': 'Essential analysis not found.'},
                    status=status.HTTP_404_NOT_FOUND
                )

            # Check perspective permissions
            if instance.perspective == 'candidate' and request.user.profile_type == 'Employer':
                return Response(
                    {'error': 'You do not have permission to view candidate analyses.'},
                    status=status.HTTP_403_FORBIDDEN
                )

            if instance.perspective == 'employer' and request.user.profile_type == 'Candidate':
                return Response(
                    {'error': 'You do not have permission to view employer analyses.'},
                    status=status.HTTP_403_FORBIDDEN
                )

            logger.info(f"Successfully retrieved essential analysis request with ID: {instance.id}")

            serializer = self.get_serializer(instance)
            return Response(serializer.data)

        except Exception as e:
            logger.error(f"Unexpected error retrieving analysis: {str(e)}", exc_info=True)
            return Response(
                {'error': 'An error occurred while retrieving the analysis.'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    @action(detail=False, methods=['get'], url_path='history')
    def history(self, request):
        """
        List the user's past analyses with support for analysis_level filtering.
        
        FIXED: Now supports analysis_level parameter from frontend:
        - 'all' or missing: Return both essential and deep analysis
        - 'essential': Return only essential analysis  
        - 'deep': Return only deep analysis
        """
        try:
            # FIXED: Start with base queryset for user
            queryset = AnalysisRequest.objects.filter(user=request.user)
            
            # CRITICAL FIX: Apply analysis_level filter if provided
            # Handle both DRF Request (query_params) and Django HttpRequest (GET)
            query_params = getattr(request, 'query_params', request.GET)
            analysis_level = query_params.get('analysis_level')
            if analysis_level and analysis_level != 'all':
                queryset = queryset.filter(analysis_level=analysis_level)
                logger.info(f"History filtered to analysis_level: {analysis_level}")
            else:
                logger.info("History showing all analysis levels (essential + deep)")

            # Apply other filters (with same compatibility fix)
            if query_params.get('status'):
                queryset = queryset.filter(status=query_params.get('status'))
            if query_params.get('perspective'):
                queryset = queryset.filter(perspective=query_params.get('perspective'))
            if query_params.get('search'):
                search_term = query_params.get('search')
                queryset = queryset.filter(
                    Q(job_description__icontains=search_term)
                )

            # Apply ordering
            sort_param = query_params.get('sort', '-created_at')
            valid_sort_fields = ['created_at', 'completed_at', 'status']
            sort_field = sort_param.lstrip('-')
            if sort_field in valid_sort_fields:
                queryset = queryset.order_by(sort_param)
            else:
                queryset = queryset.order_by('-created_at')

            # Pagination
            try:
                limit = max(1, min(int(query_params.get('limit', 10)), 100))
                offset = max(0, int(query_params.get('offset', 0)))
            except ValueError:
                limit = 10
                offset = 0

            total_count = queryset.count()
            analyses = queryset[offset:offset + limit]

            # Serialize results
            serializer = AnalysisRequestListSerializer(analyses, many=True)

            return Response({
                'count': total_count,
                'results': serializer.data
            })

        except Exception as e:
            logger.error(f"Error in analysis history endpoint: {str(e)}", exc_info=True)
            return Response(
                {"error": "Failed to load analysis history."},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )

    @action(detail=True, methods=['post'], url_path='cancel')
    def cancel(self, request, pk=None):
        """
        Cancel an ongoing essential analysis.
        """
        try:
            # Get the analysis (essential only)
            analysis = AnalysisRequest.objects.get(
                id=pk,
                user=request.user,
                analysis_level='essential'
            )

            # Check if can be cancelled
            if analysis.status not in ['pending', 'processing']:
                return Response(
                    {'error': 'Only pending or processing analyses can be cancelled.'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Update status to cancelled
            with transaction.atomic():
                analysis.status = 'cancelled'
                analysis.save(update_fields=['status', 'updated_at'])

                # Cancel all pending or processing results
                analysis.results.filter(status__in=['pending', 'processing']).update(
                    status='cancelled'
                )

            return Response(status=status.HTTP_204_NO_CONTENT)

        except AnalysisRequest.DoesNotExist:
            return Response(
                {'error': 'Essential analysis not found.'},
                status=status.HTTP_404_NOT_FOUND
            )
        except Exception as e:
            logger.error(f"Error cancelling analysis: {str(e)}", exc_info=True)
            return Response(
                {'error': 'An unexpected error occurred while cancelling the analysis.'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )

    @action(detail=True, methods=['get'], url_path='status')
    def status(self, request, pk=None):
        """
        Get the current status of an analysis request (lightweight response).
        This endpoint is used by the frontend for polling during analysis processing.
        """
        try:
            logger.info(f"Status check requested for analysis ID: {pk}")

            # Check if the ID is valid
            if pk in ['NaN', 'null', 'undefined']:
                logger.warning(f"Invalid analysis ID received for status check: {pk}")
                return Response(
                    {'error': 'Invalid analysis ID provided.'},
                    status=status.HTTP_400_BAD_REQUEST
                )

            # Get the analysis request (essential only)
            try:
                analysis = AnalysisRequest.objects.get(
                    id=pk,
                    user=request.user,
                    analysis_level='essential'
                )
            except AnalysisRequest.DoesNotExist:
                logger.warning(f"Analysis not found for status check: {pk}")
                return Response(
                    {'error': 'Essential analysis not found.'},
                    status=status.HTTP_404_NOT_FOUND
                )

            # Calculate progress based on analysis results
            total_components = analysis.results.count()
            completed_components = analysis.results.filter(status='completed').count()
            
            if total_components > 0:
                progress = (completed_components / total_components) * 100
            else:
                progress = 0 if analysis.status == 'pending' else 100

            # Return lightweight status response
            status_data = {
                'id': str(analysis.id),
                'status': analysis.status,
                'progress': progress,
                'created_at': analysis.created_at.isoformat(),
                'updated_at': analysis.updated_at.isoformat()
            }

            logger.info(f"Status check successful for analysis {pk}: {analysis.status} ({progress}% complete)")
            return Response(status_data)

        except Exception as e:
            logger.error(f"Unexpected error in status check for analysis {pk}: {str(e)}", exc_info=True)
            return Response(
                {'error': 'An error occurred while checking analysis status.'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


