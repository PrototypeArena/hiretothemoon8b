# profiles_urls.py
from django.urls import path
from .profile_views import (
    MeView, ProfileView, AvatarUploadView, CandidateProfileView, EmployerProfileView
)

urlpatterns = [
    # General profile endpoints
    path('me/', MeView.as_view(), name='profile-me'),
    path('me/upload-avatar/', AvatarUploadView.as_view(), name='profile-upload-avatar'),
    
    # Role-specific profile endpoints
    path('me/employer/', EmployerProfileView.as_view(), name='profile-employer'),
    path('me/candidate/', CandidateProfileView.as_view(), name='profile-candidate'),
]