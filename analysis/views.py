import logging
from rest_framework import views, viewsets, permissions, status, mixins, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from django.shortcuts import get_object_or_404
from django.conf import settings
from django.db import transaction
from django_filters.rest_framework import DjangoFilterBackend

from .models import Document, AnalysisType, AnalysisRequest, AnalysisResult
from .serializers import (
    DocumentSerializer,
    SavedDocumentSerializer,
    ResumeUploadSerializer,
    JobDescriptionSerializer,
    AnalysisTypeSerializer,
    AnalysisRequestSerializer,
    AnalysisRequestListSerializer,
    AnalysisResultSerializer,
    AnalysisRequestCreateSerializer
)
from .permissions import (
    CanSubmitResume,
    CanSubmitJobDescription,
    CanViewCandidateAnalysis,
    CanViewEmployerAnalysis,
    IsAnalysisOwner,
    IsDocumentOwner
)
from .file_processing.services import (
    process_resume_file,
    process_job_description,
    get_saved_documents,
    delete_document,
    DocumentProcessingError
)
from .services import AnalysisService, AnalysisError

logger = logging.getLogger(__name__)


class DocumentUploadView(viewsets.GenericViewSet):
    """
    API endpoint for uploading and processing document files.
    
    NOTE: Resume uploads only accept PDF files. The system does not extract text from
    the PDF files; they are passed directly to the analysis engine. Only file size and
    page count are validated.
    """
    parser_classes = (MultiPartParser, FormParser, JSONParser)
    
    def get_permissions(self):
        """
        Get the permissions that the request should be checked against.
        """
        if self.action == 'upload_resume':
            return [permissions.IsAuthenticated(), CanSubmitResume()]
        elif self.action == 'submit_job_description':
            return [permissions.IsAuthenticated(), CanSubmitJobDescription()]
        return [permissions.IsAuthenticated()]
    
    @action(detail=False, methods=['post'], url_path='resume')
    def upload_resume(self, request):
        """
        Upload and process a resume file.
        
        IMPORTANT: Only PDF files are accepted. The system does not extract text from
        the PDF; it only validates the file size and page count before passing it to
        the analysis engine.
        """
        serializer = ResumeUploadSerializer(data=request.data)
        
        if serializer.is_valid():
            try:
                file = serializer.validated_data['file']
                title = serializer.validated_data.get('title')
                save_for_future = serializer.validated_data.get('save_for_future', False)
                
                # Process the resume file
                document, extracted_text = process_resume_file(
                    file=file,
                    user=request.user,
                    save_for_future=save_for_future,
                    title=title
                )
                
                # Return the processed document
                document_serializer = DocumentSerializer(document)
                return Response(document_serializer.data, status=status.HTTP_201_CREATED)
            
            except DocumentProcessingError as e:
                return Response(
                    {'error': str(e)},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            except Exception as e:
                logger.error(f"Error processing resume upload: {str(e)}", exc_info=True)
                return Response(
                    {'error': 'An unexpected error occurred while processing the resume.'},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    @action(detail=False, methods=['post'], url_path='job-description')
    def submit_job_description(self, request):
        """
        Submit and process a job description.
        """
        serializer = JobDescriptionSerializer(data=request.data)
        
        if serializer.is_valid():
            try:
                text = serializer.validated_data['text']
                title = serializer.validated_data.get('title')
                save_for_future = serializer.validated_data.get('save_for_future', False)
                
                # Process the job description
                document, normalized_text = process_job_description(
                    text=text,
                    user=request.user,
                    save_for_future=save_for_future,
                    title=title
                )
                
                # Return the processed document
                document_serializer = DocumentSerializer(document)
                return Response(document_serializer.data, status=status.HTTP_201_CREATED)
            
            except DocumentProcessingError as e:
                return Response(
                    {'error': str(e)},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            except Exception as e:
                logger.error(f"Error processing job description: {str(e)}", exc_info=True)
                return Response(
                    {'error': 'An unexpected error occurred while processing the job description.'},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class SavedDocumentViewSet(mixins.ListModelMixin,
                          mixins.RetrieveModelMixin,
                          mixins.DestroyModelMixin,
                          viewsets.GenericViewSet):
    """
    API endpoint for managing saved documents.
    """
    serializer_class = SavedDocumentSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        """
        Return documents saved by the current user.
        """
        user = self.request.user
        return Document.objects.filter(user=user, is_saved=True).order_by('-created_at')
    
    def get_permissions(self):
        """
        Get the permissions that the request should be checked against.
        """
        if self.action in ['retrieve', 'destroy']:
            return [permissions.IsAuthenticated(), IsDocumentOwner()]
        return [permissions.IsAuthenticated()]
    
    @action(detail=False, methods=['get'], url_path='resumes')
    def saved_resumes(self, request):
        """
        List saved resumes.
        """
        documents = get_saved_documents(request.user, document_type='resume')
        serializer = SavedDocumentSerializer(documents, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], url_path='job-descriptions')
    def saved_job_descriptions(self, request):
        """
        List saved job descriptions.
        """
        documents = get_saved_documents(request.user, document_type='job_description')
        serializer = SavedDocumentSerializer(documents, many=True)
        return Response(serializer.data)
    
    def retrieve(self, request, *args, **kwargs):
        """
        Retrieve a specific saved document.
        """
        instance = self.get_object()
        serializer = DocumentSerializer(instance)
        return Response(serializer.data)
    
    def destroy(self, request, *args, **kwargs):
        """
        Delete a saved document.
        """
        try:
            document_id = kwargs['pk']
            delete_document(document_id, request.user)
            return Response(status=status.HTTP_204_NO_CONTENT)
        except DocumentProcessingError as e:
            return Response({'error': str(e)}, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            logger.error(f"Error deleting document: {str(e)}", exc_info=True)
            return Response(
                {'error': 'An unexpected error occurred.'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class AnalysisTypeViewSet(mixins.ListModelMixin,
                          mixins.RetrieveModelMixin,
                          viewsets.GenericViewSet):
    """
    API endpoint for listing and retrieving analysis types.
    """
    serializer_class = AnalysisTypeSerializer
    permission_classes = [permissions.IsAuthenticated]
    queryset = AnalysisType.objects.filter(is_active=True)
    lookup_field = 'slug'
    
    def get_queryset(self):
        """
        Filter analysis types based on user profile type.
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
        
        # Filter by perspective and active status
        return AnalysisType.objects.filter(
            perspective__in=perspectives,
            is_active=True
        ).order_by('analysis_level', 'name')


class AnalysisRequestViewSet(mixins.CreateModelMixin,
                            mixins.RetrieveModelMixin,
                            mixins.ListModelMixin,
                            viewsets.GenericViewSet):
    """
    API endpoint for creating, retrieving, and listing analysis requests.
    """
    permission_classes = [permissions.IsAuthenticated]
    parser_classes = (MultiPartParser, FormParser, JSONParser)
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_fields = ['analysis_level', 'perspective', 'status']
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
        Apply perspective filters based on user type.
        """
        user = self.request.user
        
        # Filter by user
        queryset = AnalysisRequest.objects.filter(user=user)
        
        # Additional filtering based on user type (perspective)
        if user.profile_type == 'Candidate':
            queryset = queryset.filter(perspective='candidate')
        elif user.profile_type == 'Employer':
            queryset = queryset.filter(perspective='employer')
        # Premium users can see all perspectives
        
        return queryset
    
    def get_permissions(self):
        """
        Get the permissions that the request should be checked against.
        Based on the action and analysis perspective.
        """
        if self.action == 'create':
            # For create, we'll check perspective in the create method
            return [permissions.IsAuthenticated()]
        
        if self.action in ['retrieve', 'list']:
            # For retrieving, need proper perspective permission
            return [permissions.IsAuthenticated(), IsAnalysisOwner()]
        
        return [permissions.IsAuthenticated()]
    
    def create(self, request, *args, **kwargs):
        """
        Create a new analysis request.
        """
        serializer = self.get_serializer(data=request.data)
        
        if serializer.is_valid():
            try:
                # Get serializer data
                analysis_level = serializer.validated_data['analysis_level']
                resume_id = serializer.validated_data.get('resume_id')
                resume_file = serializer.validated_data.get('resume_file')
                job_description_id = serializer.validated_data.get('job_description_id')
                job_description_text = serializer.validated_data.get('job_description_text')
                save_documents = serializer.validated_data.get('save_documents', False)
                
                # Check permission based on user type and analysis level
                user_type = request.user.profile_type
                if user_type == 'Candidate' and analysis_level == 'deep':
                    # Verify candidate can use deep analysis
                    # This is a business logic check - premium feature validation
                    pass  # Handled in the service layer
                
                # Create the analysis request
                analysis_request = AnalysisService.create_analysis_request(
                    user=request.user,
                    analysis_level=analysis_level,
                    resume_id=resume_id,
                    resume_file=resume_file,
                    job_description_id=job_description_id,
                    job_description_text=job_description_text,
                    save_documents=save_documents
                )
                
                # Return the created analysis request
                response_serializer = AnalysisRequestSerializer(analysis_request)
                return Response(response_serializer.data, status=status.HTTP_201_CREATED)
            
            except AnalysisError as e:
                return Response(
                    {'error': str(e)},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            except ValueError as e:
                return Response(
                    {'error': str(e)},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            except Exception as e:
                logger.error(f"Error creating analysis request: {str(e)}", exc_info=True)
                return Response(
                    {'error': 'An unexpected error occurred while creating the analysis.'},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    def retrieve(self, request, *args, **kwargs):
        """
        Retrieve a specific analysis request with results.
        """
        instance = self.get_object()
        
        # Check if user has permission to view this analysis perspective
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
        
        serializer = self.get_serializer(instance)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'], url_path='history')
    def history(self, request):
        """
        List the user's past analyses with advanced filtering, sorting, and pagination options.
        
        Query Parameters:
            - analysis_level: Filter by analysis level ('essential' or 'deep')
            - perspective: Filter by perspective ('candidate', 'employer', or 'both')
            - status: Filter by status ('pending', 'processing', 'completed', 'failed', 'cancelled')
            - date_from: Filter by creation date (format: YYYY-MM-DD)
            - date_to: Filter by creation date (format: YYYY-MM-DD)
            - completed_from: Filter by completion date (format: YYYY-MM-DD)
            - completed_to: Filter by completion date (format: YYYY-MM-DD)
            - min_score: Filter by minimum overall score (0-100)
            - max_score: Filter by maximum overall score (0-100)
            - component: Filter by analysis component type (e.g., 'profile', 'skills', etc.)
            - search: Text search in job description
            - sort: Field to sort by (default: '-created_at')
                Available sort fields: created_at, completed_at, status, analysis_level, overall_score
                Prefix with '-' for descending order
            - limit: Number of results per page (default: 10)
            - offset: Offset for pagination (default: 0)
        
        Returns:
            - count: Total number of matching analyses
            - next: URL for next page (if available)
            - previous: URL for previous page (if available)
            - results: List of analysis requests
        """
        # Build filters from query params
        filters = {}
        
        # Basic filters
        for field in ['analysis_level', 'perspective', 'status']:
            if request.query_params.get(field):
                filters[field] = request.query_params.get(field)
        
        # Date range filters
        for field in ['date_from', 'date_to', 'completed_from', 'completed_to']:
            if request.query_params.get(field):
                try:
                    # Convert to datetime if provided
                    from django.utils.dateparse import parse_date
                    date_val = parse_date(request.query_params.get(field))
                    if date_val:
                        filters[field] = date_val
                except (ValueError, TypeError):
                    pass  # Ignore invalid date formats
        
        # Numeric range filters
        for field in ['min_score', 'max_score']:
            if request.query_params.get(field):
                try:
                    val = float(request.query_params.get(field))
                    filters[field] = val
                except (ValueError, TypeError):
                    pass  # Ignore invalid numeric values
        
        # Component filter
        if request.query_params.get('component'):
            component = request.query_params.get('component')
            # Check if it's a valid component type
            from .models import AnalysisType
            if component in dict(AnalysisType.COMPONENT_TYPE_CHOICES):
                filters['component'] = component
        
        # Search filter
        if request.query_params.get('search'):
            filters['search'] = request.query_params.get('search')
        
        # Sorting
        valid_sort_fields = ['created_at', 'completed_at', 'status', 'analysis_level', 'overall_score']
        sort_param = request.query_params.get('sort', '-created_at')
        
        # Validate sort field
        sort_field = sort_param.lstrip('-')
        if sort_field not in valid_sort_fields:
            sort_param = '-created_at'  # Default to creation date, descending
        
        # Pagination parameters
        try:
            limit = max(1, min(int(request.query_params.get('limit', 10)), 100))
            offset = max(0, int(request.query_params.get('offset', 0)))
        except ValueError:
            limit = 10
            offset = 0
        
        # Get analyses with sorting and pagination
        analyses, total_count = AnalysisService.get_user_analyses(
            user=request.user,
            limit=limit,
            offset=offset,
            filters=filters,
            ordering=sort_param
        )
        
        # Serialize the results
        serializer = AnalysisRequestListSerializer(analyses, many=True)
        
        # Build next and previous URLs
        base_url = request.build_absolute_uri(request.path)
        query_params = request.query_params.copy()
        
        # Next page URL
        next_url = None
        if offset + limit < total_count:
            query_params['offset'] = offset + limit
            query_params['limit'] = limit
            next_url = f"{base_url}?{query_params.urlencode()}"
        
        # Previous page URL
        previous_url = None
        if offset - limit >= 0:
            query_params['offset'] = max(0, offset - limit)
            query_params['limit'] = limit
            previous_url = f"{base_url}?{query_params.urlencode()}"
        
        # Return paginated response with links
        return Response({
            'count': total_count,
            'next': next_url,
            'previous': previous_url,
            'results': serializer.data
        })
        
    @action(detail=True, methods=['post'], url_path='cancel')
    def cancel(self, request, pk=None):
        """
        Cancel an ongoing analysis.
        Only works if the analysis is in 'pending' or 'processing' status.
        """
        try:
            # Get the analysis
            analysis = self.get_object()
            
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
            
            # If credit reservation exists, refund it
            if analysis.credit_reservation:
                try:
                    from credits.services import CreditService
                    CreditService.refund_reservation(
                        analysis.credit_reservation,
                        reason="Analysis cancelled by user"
                    )
                except Exception as e:
                    logger.error(f"Error refunding credits on cancellation: {str(e)}")
            
            return Response(status=status.HTTP_204_NO_CONTENT)
            
        except Exception as e:
            logger.error(f"Error cancelling analysis: {str(e)}", exc_info=True)
            return Response(
                {'error': 'An unexpected error occurred while cancelling the analysis.'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )