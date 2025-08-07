# Update user_accounts/urls.py
from django.urls import path
from .views import (
    RegisterView, VerifyEmailView, ResendVerificationView, AcceptTermsView, 
    UpdateEmailView, VerifyEmailChangeView
)
from .profile_views import (
    MeView, ProfileView, AvatarUploadView, CandidateProfileView, EmployerProfileView
)

urlpatterns = [
    # Registration and verification endpoints
    path('register/', RegisterView.as_view(), name='register'),
    path('verify-email/', VerifyEmailView.as_view(), name='verify-email'),
    path('resend-verification/', ResendVerificationView.as_view(), name='resend-verification'),
    path('accept-terms/', AcceptTermsView.as_view(), name='accept-terms'),
    
    # User profile endpoints
    path('me/', MeView.as_view(), name='me'),
    path('profile/', ProfileView.as_view(), name='profile'),
    path('profile/upload-avatar/', AvatarUploadView.as_view(), name='upload-avatar'),
    
    # Role-specific profile endpoints
    path('profile/candidate/', CandidateProfileView.as_view(), name='candidate-profile'),
    path('profile/employer/', EmployerProfileView.as_view(), name='employer-profile'),
    
    # Email change endpoints
    path('update-email/', UpdateEmailView.as_view(), name='update-email'),
    path('verify-email-change/', VerifyEmailChangeView.as_view(), name='verify-email-change'),
]