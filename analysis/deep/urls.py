# ====================================================================
# DEEP ANALYSIS URL ROUTING - ISOLATED FROM ESSENTIAL ANALYSIS
# ====================================================================

from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .views import DeepAnalysisViewSet

app_name = 'deep_analysis'

# Create router for deep analysis endpoints
router = DefaultRouter()
router.register(r'', DeepAnalysisViewSet, basename='deep-analysis')

urlpatterns = [
    # Deep Analysis API endpoints
    # POST /api/v1/analysis/deep/request/    - Create new deep analysis
    # GET  /api/v1/analysis/deep/{uuid}/     - Get analysis results by UUID  
    # GET  /api/v1/analysis/deep/history/    - Get user's deep analysis history
    # POST /api/v1/analysis/deep/{uuid}/cancel/ - Cancel analysis
    # GET  /api/v1/analysis/deep/system-status/ - System status (admin)
    
    path('', include(router.urls)),
]