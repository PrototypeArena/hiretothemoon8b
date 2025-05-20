from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    DocumentUploadView, 
    SavedDocumentViewSet,
    AnalysisTypeViewSet,
    AnalysisRequestViewSet
)

app_name = 'analysis'

# Set up router for document viewsets
router = DefaultRouter()
router.register(r'documents', SavedDocumentViewSet, basename='documents')
router.register(r'upload', DocumentUploadView, basename='upload')
router.register(r'types', AnalysisTypeViewSet, basename='analysis-types')
router.register(r'request', AnalysisRequestViewSet, basename='analysis-request')

urlpatterns = [
    # Include router URLs
    path('', include(router.urls)),
    
    # Document upload endpoints
    path('documents/upload/resume/', DocumentUploadView.as_view({'post': 'upload_resume'}), name='upload-resume'),
    path('documents/upload/job-description/', DocumentUploadView.as_view({'post': 'submit_job_description'}), name='submit-job-description'),
    
    # Analysis request endpoints
    path('request/', AnalysisRequestViewSet.as_view({'post': 'create', 'get': 'list'}), name='analysis-request-list'),
    path('request/<uuid:pk>/', AnalysisRequestViewSet.as_view({'get': 'retrieve'}), name='analysis-request-detail'),
    path('request/<uuid:pk>/cancel/', AnalysisRequestViewSet.as_view({'post': 'cancel'}), name='analysis-request-cancel'),
    path('history/', AnalysisRequestViewSet.as_view({'get': 'history'}), name='analysis-history'),
    
    # Analysis types endpoints
    path('types/', AnalysisTypeViewSet.as_view({'get': 'list'}), name='analysis-types-list'),
    path('types/<slug:slug>/', AnalysisTypeViewSet.as_view({'get': 'retrieve'}), name='analysis-types-detail'),
]