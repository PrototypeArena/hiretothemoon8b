from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import (
    AnalysisTypeViewSet,
    AnalysisRequestViewSet,
    DocumentCompatibilityViewSet
)

app_name = 'analysis'

# FRONTEND COMPATIBILITY: Complete API contract for multiple frontends
router = DefaultRouter()
router.register(r'types', AnalysisTypeViewSet, basename='analysis-types')
router.register(r'request', AnalysisRequestViewSet, basename='analysis-request')
router.register(r'documents', DocumentCompatibilityViewSet, basename='documents')

urlpatterns = [
    # SPECIFIC ENDPOINTS FIRST - Django matches URLs in order
    # FRONTEND COMPATIBILITY: Document endpoints that frontends expect
    path('documents/upload/resume/', DocumentCompatibilityViewSet.as_view({'post': 'upload_resume'}), name='upload-resume'),
    path('documents/upload/job-description/', DocumentCompatibilityViewSet.as_view({'post': 'upload_job_description'}), name='upload-job-description'),
    
    # ESSENTIAL ANALYSIS ENDPOINTS - database-only storage
    path('request/', AnalysisRequestViewSet.as_view({'post': 'create', 'get': 'list'}), name='analysis-request-list'),
    path('request/<uuid:pk>/', AnalysisRequestViewSet.as_view({'get': 'retrieve'}), name='analysis-request-detail'),
    path('request/<uuid:pk>/cancel/', AnalysisRequestViewSet.as_view({'post': 'cancel'}), name='analysis-request-cancel'),
    path('history/', AnalysisRequestViewSet.as_view({'get': 'history'}), name='analysis-history'),
    
    # DEEP ANALYSIS ENDPOINTS - COMPLETE ISOLATION
    path('deep/', include('analysis.deep.urls')),
    
    # ANALYSIS TYPES ENDPOINTS  
    path('types/', AnalysisTypeViewSet.as_view({'get': 'list'}), name='analysis-types-list'),
    path('types/<slug:slug>/', AnalysisTypeViewSet.as_view({'get': 'retrieve'}), name='analysis-types-detail'),
    
    # ROUTER URLs LAST - This includes /documents/{id}/ for retrieve
    path('', include(router.urls)),
]