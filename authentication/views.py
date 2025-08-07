from django.utils import timezone
from django.contrib.auth import authenticate
from datetime import timedelta
import random
import re
from rest_framework import status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError

from user_accounts.models import User
from authentication.models import AuthToken
from audit.models import AuthAuditLog
from user_accounts.utils import send_password_changed_email, send_account_locked_email, send_password_reset_email
from authentication.throttling import (
    AuthenticationRateThrottle,
    PasswordResetRateThrottle,
    EmailVerificationRateThrottle
)


class LoginView(APIView):
    """
    API endpoint for user login.
    Accepts email and password, returns JWT access and refresh tokens.
    Rate limited to prevent brute force attacks.
    """
    permission_classes = [AllowAny]
    throttle_classes = [AuthenticationRateThrottle]

    def post(self, request):
        # Get credentials from request
        email = request.data.get('email')
        password = request.data.get('password')

        if not email or not password:
            return Response({
                'error': 'Email and password are required'
            }, status=status.HTTP_400_BAD_REQUEST)

        # Check if account is locked
        try:
            user = User.objects.get(email=email)
            if user.lock_until and user.lock_until > timezone.now():
                # Account is locked
                AuthAuditLog.objects.create(
                    user=user,
                    action='LOGIN_FAILED',
                    ip_address=request.META.get('REMOTE_ADDR'),
                    user_agent=request.META.get('HTTP_USER_AGENT'),
                    status='ACCOUNT_LOCKED',
                    details={'email': email}
                )
                return Response({
                    'error': 'Account is temporarily locked due to multiple failed login attempts'
                }, status=status.HTTP_401_UNAUTHORIZED)
        except User.DoesNotExist:
            # We'll handle this in the authentication step
            pass

        # Authenticate user
        user = authenticate(email=email, password=password)

        if user is not None:
            # Successful login
            # Update last login timestamp
            user.last_login = timezone.now()
            user.failed_login_attempts = 0  # Reset failed attempts
            user.save()

            # Generate JWT token
            refresh = RefreshToken.for_user(user)
            access_token = str(refresh.access_token)
            refresh_token = str(refresh)

            # First, invalidate any existing unused refresh tokens for this user
            AuthToken.objects.filter(
                user=user,
                token_type='Refresh',
                is_used=False
            ).update(is_used=True, used_at=timezone.now())
            
            # Then store the new refresh token in database
            expires_at = timezone.now() + timedelta(days=7)  # 7 days expiration
            AuthToken.objects.create(
                user=user,
                token=refresh_token,
                expires_at=expires_at,
                token_type='Refresh',
                client_ip=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                details=None  # Explicitly set to None to avoid DB errors
            )

            # Create audit log
            AuthAuditLog.objects.create(
                user=user,
                action='LOGIN',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='SUCCESS',
                details={'email': email}
            )

            # Return tokens in response
            return Response({
                'access_token': access_token,
                'refresh_token': refresh_token,
                'user_id': user.id
            }, status=status.HTTP_200_OK)
        else:
            # Failed login
            try:
                user = User.objects.get(email=email)
                # Increment failed login attempts
                user.failed_login_attempts += 1
                
                # Lock account if too many failed attempts
                if user.failed_login_attempts >= 5:
                    lock_duration_minutes = 30
                    user.lock_until = timezone.now() + timedelta(minutes=lock_duration_minutes)
                    lock_status = 'ACCOUNT_LOCKED'
                    
                    # Send account locked notification email
                    ip_address = request.META.get('REMOTE_ADDR')
                    user_agent = request.META.get('HTTP_USER_AGENT')
                    send_account_locked_email(
                        user.email, 
                        lock_duration_minutes=lock_duration_minutes,
                        user_id=user.id,
                        ip_address=ip_address,
                        user_agent=user_agent
                    )
                else:
                    lock_status = 'ATTEMPT_FAILED'
                
                user.last_failed_login = timezone.now()
                user.save()

                # Create audit log
                AuthAuditLog.objects.create(
                    user=user,
                    action='LOGIN_FAILED',
                    ip_address=request.META.get('REMOTE_ADDR'),
                    user_agent=request.META.get('HTTP_USER_AGENT'),
                    status=lock_status,
                    details={'email': email, 'attempts': user.failed_login_attempts}
                )
            except User.DoesNotExist:
                # Don't reveal if user exists or not
                # Still log the attempt without a user reference
                AuthAuditLog.objects.create(
                    user=None,
                    action='LOGIN_FAILED',
                    ip_address=request.META.get('REMOTE_ADDR'),
                    user_agent=request.META.get('HTTP_USER_AGENT'),
                    status='USER_NOT_FOUND',
                    details={'email': email}
                )

            # Return generic error response to prevent user enumeration
            return Response({
                'error': 'Invalid credentials'
            }, status=status.HTTP_401_UNAUTHORIZED)


class TokenRefreshView(APIView):
    """
    API endpoint for refreshing access tokens using a refresh token.
    Rate limited to prevent token farming attacks.
    """
    permission_classes = [AllowAny]
    throttle_classes = [AuthenticationRateThrottle]

    def post(self, request):
        # Get refresh token from request
        refresh_token = request.data.get('refresh_token')
        
        if not refresh_token:
            return Response({
                'error': 'Refresh token is required'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Validate refresh token in database
        try:
            # Find token in database
            token_record = AuthToken.objects.get(
                token=refresh_token,
                token_type='Refresh',
                is_used=False,
                expires_at__gt=timezone.now()
            )
            
            # Verify JWT token is valid
            try:
                # Parse the refresh token
                refresh = RefreshToken(refresh_token)
                
                # Get the user from token
                user_id = refresh.payload.get('user_id')
                user = User.objects.get(id=user_id)
                
                # Mark existing token as used
                token_record.is_used = True
                token_record.used_at = timezone.now()
                token_record.save()
                
                # Create new tokens
                new_refresh = RefreshToken.for_user(user)
                access_token = str(new_refresh.access_token)
                new_refresh_token = str(new_refresh)
                
                # Store new refresh token in database
                expires_at = timezone.now() + timedelta(days=7)  # 7 days expiration
                AuthToken.objects.create(
                    user=user,
                    token=new_refresh_token,
                    expires_at=expires_at,
                    token_type='Refresh',
                    client_ip=request.META.get('REMOTE_ADDR'),
                    user_agent=request.META.get('HTTP_USER_AGENT'),
                    details=None  # Explicitly set to None to avoid DB errors
                )
                
                # Create audit log
                AuthAuditLog.objects.create(
                    user=user,
                    action='TOKEN_REFRESH',
                    ip_address=request.META.get('REMOTE_ADDR'),
                    user_agent=request.META.get('HTTP_USER_AGENT'),
                    status='SUCCESS',
                    details=None
                )
                
                # Return tokens in response
                return Response({
                    'access_token': access_token,
                    'refresh_token': new_refresh_token
                }, status=status.HTTP_200_OK)
                
            except TokenError as e:
                # JWT token is invalid but exists in our database
                # Mark it as used to prevent further usage
                token_record.is_used = True
                token_record.used_at = timezone.now()
                token_record.save()
                
                # Log the error
                AuthAuditLog.objects.create(
                    user=token_record.user,
                    action='TOKEN_REFRESH_FAILED',
                    ip_address=request.META.get('REMOTE_ADDR'),
                    user_agent=request.META.get('HTTP_USER_AGENT'),
                    status='TOKEN_INVALID',
                    details={'error': str(e)}
                )
                
                return Response({
                    'error': 'Invalid or expired refresh token'
                }, status=status.HTTP_401_UNAUTHORIZED)
                
        except AuthToken.DoesNotExist:
            # Token not found in database or already used or expired
            # Create audit log without user (we don't know the user)
            AuthAuditLog.objects.create(
                user=None,
                action='TOKEN_REFRESH_FAILED',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='TOKEN_NOT_FOUND',
                details={'token_prefix': refresh_token[:10] if refresh_token else None}
            )
            
            return Response({
                'error': 'Invalid or expired refresh token'
            }, status=status.HTTP_401_UNAUTHORIZED)


class LogoutView(APIView):
    """
    API endpoint for logging out by invalidating a refresh token.
    Rate limited to prevent denial of service attacks.
    """
    throttle_classes = [AuthenticationRateThrottle]
    def post(self, request):
        # Get refresh token from request
        refresh_token = request.data.get('refresh_token')
        
        if not refresh_token:
            return Response({
                'error': 'Refresh token is required'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Find and invalidate the token
        try:
            token_record = AuthToken.objects.get(
                token=refresh_token,
                token_type='Refresh',
                is_used=False,
                expires_at__gt=timezone.now()
            )
            
            # Mark token as used
            token_record.is_used = True
            token_record.used_at = timezone.now()
            token_record.save()
            
            # Create audit log
            AuthAuditLog.objects.create(
                user=token_record.user,
                action='LOGOUT',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='SUCCESS',
                details=None
            )
            
            return Response({
                'message': 'Successfully logged out'
            }, status=status.HTTP_200_OK)
            
        except AuthToken.DoesNotExist:
            # Token not found, already used, or expired
            # Without a valid token, we can't reliably determine the user
            # But we still return a success response for security reasons
            AuthAuditLog.objects.create(
                user=None,
                action='LOGOUT_FAILED',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='TOKEN_NOT_FOUND',
                details={'token_prefix': refresh_token[:10] if refresh_token else None}
            )
            
            # Return success even if token invalid - for security reasons
            # This prevents user enumeration via logout endpoint
            return Response({
                'message': 'Successfully logged out'
            }, status=status.HTTP_200_OK)


class LogoutAllView(APIView):
    """
    API endpoint for logging out from all devices by invalidating all active refresh tokens.
    Requires authentication via the access token.
    Rate limited to prevent abuse of token invalidation.
    """
    throttle_classes = [AuthenticationRateThrottle]
    def post(self, request):
        # Get user from authenticated request
        user = request.user
        
        # Find and invalidate all active tokens
        active_tokens = AuthToken.objects.filter(
            user=user,
            token_type='Refresh',
            is_used=False,
            expires_at__gt=timezone.now()
        )
        
        token_count = active_tokens.count()
        
        # Mark all tokens as used
        for token in active_tokens:
            token.is_used = True
            token.used_at = timezone.now()
            token.save()
        
        # Create audit log
        AuthAuditLog.objects.create(
            user=user,
            action='LOGOUT_ALL',
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT'),
            status='SUCCESS',
            details={'token_count': token_count}
        )
        
        return Response({
            'message': 'Successfully logged out from all devices',
            'devices_count': token_count
        }, status=status.HTTP_200_OK)


class ForgotPasswordView(APIView):
    """
    API endpoint for initiating a password reset.
    Sends a password reset code to the user's email.
    Rate limited to prevent email flooding and user enumeration.
    """
    permission_classes = [AllowAny]
    throttle_classes = [PasswordResetRateThrottle]
    
    def post(self, request):
        # Get email from request
        email = request.data.get('email')
        
        if not email:
            return Response({
                'error': 'Email is required'
            }, status=status.HTTP_400_BAD_REQUEST)
            
        # Check if user exists
        try:
            user = User.objects.get(email=email, is_active=True)
            
            # Invalidate any existing reset tokens
            AuthToken.objects.filter(
                user=user, 
                token_type='Reset',
                is_used=False
            ).update(is_used=True, used_at=timezone.now())
            
            # Generate reset code - 6-digit number
            reset_code = ''.join([str(random.randint(0, 9)) for _ in range(6)])
            
            # Store reset token with 24-hour expiration
            expires_at = timezone.now() + timedelta(hours=24)
            AuthToken.objects.create(
                user=user,
                token=reset_code,
                expires_at=expires_at,
                token_type='Reset',
                client_ip=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                details=None  # Explicitly set to None to avoid DB errors
            )
            
            # Create audit log
            AuthAuditLog.objects.create(
                user=user,
                action='PASSWORD_RESET_REQUEST',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='EMAIL_SENT',
                details={'email': email}
            )
            
            # Send reset code via email
            ip_address = request.META.get('REMOTE_ADDR')
            user_agent = request.META.get('HTTP_USER_AGENT')
            send_password_reset_email(user.email, reset_code, user.id, ip_address, user_agent)
            
        except User.DoesNotExist:
            # We don't want to reveal if the email exists or not
            # Log the attempt for security monitoring
            AuthAuditLog.objects.create(
                user=None,
                action='PASSWORD_RESET_REQUEST',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='USER_NOT_FOUND',
                details={'email': email}
            )
        
        # Always return a success response for security (prevents email enumeration)
        return Response({
            'message': 'If an account with this email exists, a password reset code has been sent'
        }, status=status.HTTP_200_OK)


class ResetPasswordView(APIView):
    """
    API endpoint for resetting a password using a reset code.
    Rate limited to prevent brute force attacks on reset codes.
    """
    permission_classes = [AllowAny]
    throttle_classes = [PasswordResetRateThrottle]
    
    def post(self, request):
        # Get data from request
        email = request.data.get('email')
        code = request.data.get('code')
        new_password = request.data.get('new_password')
        
        # Validate required fields
        if not email or not code or not new_password:
            return Response({
                'error': 'Email, reset code, and new password are required'
            }, status=status.HTTP_400_BAD_REQUEST)
            
        # Validate password strength
        if len(new_password) < 8:
            return Response({
                'error': 'Password must be at least 8 characters long'
            }, status=status.HTTP_400_BAD_REQUEST)
            
        # Check for at least one number
        if not re.search(r'\d', new_password):
            return Response({
                'error': 'Password must contain at least one number'
            }, status=status.HTTP_400_BAD_REQUEST)
            
        # Check for at least one special character
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', new_password):
            return Response({
                'error': 'Password must contain at least one special character'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Verify reset code
        try:
            # Find the user
            user = User.objects.get(email=email, is_active=True)
            
            # Check if the reset code is valid
            try:
                token = AuthToken.objects.get(
                    user=user,
                    token=code,
                    token_type='Reset',
                    is_used=False,
                    expires_at__gt=timezone.now()
                )
                
                # Mark the reset token as used
                token.is_used = True
                token.used_at = timezone.now()
                token.save()
                
                # Invalidate all refresh tokens for this user (logout from all devices)
                AuthToken.objects.filter(
                    user=user,
                    token_type='Refresh',
                    is_used=False
                ).update(is_used=True, used_at=timezone.now())
                
                # Set the new password
                user.set_password(new_password)
                user.save()
                
                # Send password changed confirmation email
                ip_address = request.META.get('REMOTE_ADDR')
                user_agent = request.META.get('HTTP_USER_AGENT')
                send_password_changed_email(
                    user.email, 
                    ip_address=ip_address, 
                    user_agent=user_agent,
                    user_id=user.id
                )
                
                # Create audit log
                AuthAuditLog.objects.create(
                    user=user,
                    action='PASSWORD_RESET',
                    ip_address=ip_address,
                    user_agent=user_agent,
                    status='SUCCESS',
                    details={'email': email}
                )
                
                return Response({
                    'message': 'Password reset successful'
                }, status=status.HTTP_200_OK)
                
            except AuthToken.DoesNotExist:
                # Invalid or expired reset code
                AuthAuditLog.objects.create(
                    user=user,
                    action='PASSWORD_RESET_FAILED',
                    ip_address=request.META.get('REMOTE_ADDR'),
                    user_agent=request.META.get('HTTP_USER_AGENT'),
                    status='INVALID_CODE',
                    details={'email': email}
                )
                
                return Response({
                    'error': 'Invalid or expired reset code'
                }, status=status.HTTP_400_BAD_REQUEST)
                
        except User.DoesNotExist:
            # User not found, but we don't want to reveal that
            AuthAuditLog.objects.create(
                user=None,
                action='PASSWORD_RESET_FAILED',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='USER_NOT_FOUND',
                details={'email': email}
            )
            
            # Return a generic error for security
            return Response({
                'error': 'Invalid or expired reset code'
            }, status=status.HTTP_400_BAD_REQUEST)


class ChangePasswordView(APIView):
    """
    API endpoint for authenticated users to change their password.
    Requires current password verification.
    Rate limited to prevent brute force attacks against current password.
    """
    throttle_classes = [PasswordResetRateThrottle]
    def post(self, request):
        # Get data from request
        current_password = request.data.get('current_password')
        new_password = request.data.get('new_password')
        
        # Validate required fields
        if not current_password or not new_password:
            return Response({
                'error': 'Current password and new password are required'
            }, status=status.HTTP_400_BAD_REQUEST)
            
        # Get authenticated user
        user = request.user
        
        # Verify current password
        if not user.check_password(current_password):
            # Create audit log for failed attempt
            AuthAuditLog.objects.create(
                user=user,
                action='PASSWORD_CHANGE_FAILED',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='INVALID_CURRENT_PASSWORD',
                details=None
            )
            
            return Response({
                'error': 'Current password is incorrect'
            }, status=status.HTTP_400_BAD_REQUEST)
            
        # Validate new password strength
        if len(new_password) < 8:
            return Response({
                'error': 'Password must be at least 8 characters long'
            }, status=status.HTTP_400_BAD_REQUEST)
            
        # Check for at least one number
        if not re.search(r'\d', new_password):
            return Response({
                'error': 'Password must contain at least one number'
            }, status=status.HTTP_400_BAD_REQUEST)
            
        # Check for at least one special character
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', new_password):
            return Response({
                'error': 'Password must contain at least one special character'
            }, status=status.HTTP_400_BAD_REQUEST)
            
        # Check that new password is different from current
        if current_password == new_password:
            return Response({
                'error': 'New password must be different from current password'
            }, status=status.HTTP_400_BAD_REQUEST)
            
        # Set new password
        user.set_password(new_password)
        user.save()
        
        # Invalidate all refresh tokens except current one
        # Get the current token from the request
        auth_header = request.META.get('HTTP_AUTHORIZATION', '').split()
        if len(auth_header) == 2 and auth_header[0].lower() == 'bearer':
            current_token = auth_header[1]
            # Keep track of the current session's token
            # But invalidate all others
            AuthToken.objects.filter(
                user=user, 
                token_type='Refresh',
                is_used=False
            ).exclude(
                token=current_token
            ).update(is_used=True, used_at=timezone.now())
        else:
            # If we can't identify the current token, invalidate all
            AuthToken.objects.filter(
                user=user,
                token_type='Refresh',
                is_used=False
            ).update(is_used=True, used_at=timezone.now())
        
        # Send password changed confirmation email
        ip_address = request.META.get('REMOTE_ADDR')
        user_agent = request.META.get('HTTP_USER_AGENT')
        send_password_changed_email(
            user.email, 
            ip_address=ip_address, 
            user_agent=user_agent,
            user_id=user.id
        )
        
        # Create audit log
        AuthAuditLog.objects.create(
            user=user,
            action='PASSWORD_CHANGE',
            ip_address=ip_address,
            user_agent=user_agent,
            status='SUCCESS',
            details=None
        )
        
        return Response({
            'message': 'Password changed successfully'
        }, status=status.HTTP_200_OK)
