from django.urls import path
from rest_framework_simplejwt.views import TokenVerifyView
from .views import (
    LoginView, TokenRefreshView, LogoutView, LogoutAllView,
    ForgotPasswordView, ResetPasswordView, ChangePasswordView
)

urlpatterns = [
    # Custom authentication endpoints
    path('login/', LoginView.as_view(), name='login'),
    path('logout/', LogoutView.as_view(), name='logout'),
    path('logout-all/', LogoutAllView.as_view(), name='logout_all'),
    
    # Password management
    path('forgot-password/', ForgotPasswordView.as_view(), name='forgot_password'),
    path('reset-password/', ResetPasswordView.as_view(), name='reset_password'),
    path('change-password/', ChangePasswordView.as_view(), name='change_password'),
    
    # JWT Token endpoints
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('token/verify/', TokenVerifyView.as_view(), name='token_verify'),
]