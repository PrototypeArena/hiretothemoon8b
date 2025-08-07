from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.throttling import UserRateThrottle
from django.utils import timezone
from django.conf import settings
import uuid
from datetime import timedelta
from authentication.throttling import (
    RegistrationRateThrottle,
    EmailVerificationRateThrottle,
    EmailChangeRateThrottle,
    ProfileRateThrottle
)
from .serializers import (
    UserRegistrationSerializer, UserDetailSerializer,
    UserProfileSerializer, CandidateProfileSerializer, EmployerProfileSerializer
)
from .models import User
from authentication.models import AuthToken
from audit.models import AuthAuditLog

from .utils import (
    generate_verification_code, 
    send_verification_email,
    send_welcome_email,
    send_email_change_verification,
    send_password_changed_email
)


class RegisterView(APIView):
    """
    API endpoint for user registration.
    Rate limited to prevent automated account creation and spam.
    """
    permission_classes = [AllowAny]  # Allow anyone to register
    throttle_classes = [RegistrationRateThrottle]

    def post(self, request):
        serializer = UserRegistrationSerializer(data=request.data)

        if serializer.is_valid():
            # Create user and profile
            user = serializer.save()

            # Generate verification code
            verification_code = generate_verification_code(6)  # 6-digit code
            expires_at = timezone.now() + timedelta(hours=24)

            # Store code in auth_tokens
            AuthToken.objects.create(
                user=user,
                token=verification_code,  # Use the code as the token
                expires_at=expires_at,
                token_type='EmailVerification',
                client_ip=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                details=None  # Explicitly set to None to avoid DB errors
            )

            # Update user verification_sent_at
            user.verification_sent_at = timezone.now()
            user.save()

            # Send verification email
            ip_address = request.META.get('REMOTE_ADDR')
            user_agent = request.META.get('HTTP_USER_AGENT')
            send_verification_email(user.email, verification_code, user.id, ip_address, user_agent)

            # Log registration in audit log
            AuthAuditLog.objects.create(
                user=user,
                action='REGISTER',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='SUCCESS',
                details={
                    'email': user.email,
                    'profile_type': user.profile.profile_type
                }
            )

            return Response({
                'message': 'User registered successfully. Please check your email for verification code.',
                'user_id': user.id
            }, status=status.HTTP_201_CREATED)

        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# Add to user_accounts/views.py
class VerifyEmailView(APIView):
    """
    API endpoint for email verification with verification code.
    Rate limited to prevent brute force attacks on verification codes.
    """
    permission_classes = [AllowAny]
    throttle_classes = [EmailVerificationRateThrottle]

    def post(self, request):
        code = request.data.get('code')
        email = request.data.get('email')

        if not code or not email:
            return Response({
                'error': 'Verification code and email are required'
            }, status=status.HTTP_400_BAD_REQUEST)

        try:
            # Find the user by email
            user = User.objects.get(email=email)

            # Find token in database
            auth_token = AuthToken.objects.get(
                user=user,
                token=code,
                token_type='EmailVerification',
                is_used=False,
                expires_at__gt=timezone.now()
            )

            # Mark user as verified
            user.email_verified = True
            user.save()

            # Mark token as used
            auth_token.is_used = True
            auth_token.used_at = timezone.now()
            auth_token.save()

            # Log verification in audit log
            AuthAuditLog.objects.create(
                user=user,
                action='EMAIL_VERIFY',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='SUCCESS',
                details={'email': email}
            )
            
            # Send welcome email
            ip_address = request.META.get('REMOTE_ADDR')
            user_agent = request.META.get('HTTP_USER_AGENT')
            send_welcome_email(user, ip_address, user_agent)

            return Response({
                'message': 'Email verified successfully.'
            }, status=status.HTTP_200_OK)

        except User.DoesNotExist:
            return Response({
                'error': 'User with this email not found'
            }, status=status.HTTP_404_NOT_FOUND)
        except AuthToken.DoesNotExist:
            return Response({
                'error': 'Invalid or expired verification code'
            }, status=status.HTTP_400_BAD_REQUEST)


# Add to user_accounts/views.py
class ResendVerificationView(APIView):
    """
    API endpoint to resend verification email.
    Rate limited to prevent email flooding and abuse.
    """
    permission_classes = [AllowAny]
    throttle_classes = [EmailVerificationRateThrottle]

    def post(self, request):
        email = request.data.get('email')

        if not email:
            return Response({'error': 'Email is required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = User.objects.get(email=email, is_active=True, email_verified=False)

            # Invalidate existing verification tokens
            AuthToken.objects.filter(
                user=user,
                token_type='EmailVerification',
                is_used=False
            ).update(is_used=True, used_at=timezone.now())

            # Generate new verification code
            verification_code = generate_verification_code(6)
            expires_at = timezone.now() + timedelta(hours=24)

            # Store token
            AuthToken.objects.create(
                user=user,
                token=verification_code,
                expires_at=expires_at,
                token_type='EmailVerification',
                client_ip=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT')
            )

            # Update user's verification_sent_at
            user.verification_sent_at = timezone.now()
            user.save()

            # Send verification email
            ip_address = request.META.get('REMOTE_ADDR')
            user_agent = request.META.get('HTTP_USER_AGENT')
            send_verification_email(user.email, verification_code, user.id, ip_address, user_agent)

            # Log in audit
            AuthAuditLog.objects.create(
                user=user,
                action='RESEND_VERIFICATION',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='SUCCESS',
                details={'email': email}
            )

            return Response({
                'message': 'Verification email resent successfully.'
            }, status=status.HTTP_200_OK)

        except User.DoesNotExist:
            # Don't reveal if user exists or not
            return Response({
                'message': 'If a user with this email exists, a verification email has been sent.'
            }, status=status.HTTP_200_OK)


# Add to user_accounts/views.py
class AcceptTermsView(APIView):
    """
    API endpoint for accepting terms and conditions.
    Rate limited to prevent abuse.
    """
    throttle_classes = [UserRateThrottle]  # Using default user throttle for this less-sensitive endpoint

    def post(self, request):
        user = request.user

        # Update user's terms acceptance
        user.terms_accepted = True
        user.terms_accepted_at = timezone.now()
        user.save()

        # Log in audit
        AuthAuditLog.objects.create(
            user=user,
            action='ACCEPT_TERMS',
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT'),
            status='SUCCESS',
            details=None
        )

        return Response({
            'message': 'Terms and conditions accepted successfully.'
        }, status=status.HTTP_200_OK)


class MeView(APIView):
    """
    API endpoint for retrieving and updating the authenticated user's information.
    Rate limited to prevent abuse of user info access and updates.
    """
    permission_classes = [IsAuthenticated]  # User must be authenticated
    throttle_classes = [ProfileRateThrottle]
    
    def get(self, request):
        """
        Get the current user's account information including profile.
        """
        # Use the serializer to get formatted user data
        serializer = UserDetailSerializer(request.user)
        
        # Log access attempt in audit
        AuthAuditLog.objects.create(
            user=request.user,
            action='USER_INFO_ACCESS',
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT'),
            status='SUCCESS',
            details=None
        )
        
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def patch(self, request):
        """
        Update specific fields of the user profile.
        Only allows updating terms_accepted and profile fields.
        """
        user = request.user
        
        # Extract profile data if provided
        profile_data = request.data.pop('profile', {})
        
        # Update user data (only allows updating terms_accepted)
        serializer = UserDetailSerializer(user, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            
            # Update profile if profile data is provided
            if profile_data:
                profile_serializer = UserProfileSerializer(user.profile, data=profile_data, partial=True)
                if profile_serializer.is_valid():
                    profile_serializer.save()
                else:
                    # Return validation errors for profile
                    return Response(profile_serializer.errors, status=status.HTTP_400_BAD_REQUEST)
            
            # Log update in audit
            AuthAuditLog.objects.create(
                user=user,
                action='USER_INFO_UPDATE',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='SUCCESS',
                details={'updated_fields': list(request.data.keys()) + (['profile'] if profile_data else [])}
            )
            
            # Return updated user data
            return Response(UserDetailSerializer(user).data)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProfileView(APIView):
    """
    API endpoint for managing user profiles.
    Rate limited to prevent abuse of profile updates.
    """
    permission_classes = [IsAuthenticated]
    throttle_classes = [ProfileRateThrottle]
    
    def get(self, request):
        """
        Get the current user's profile.
        Returns appropriate profile data based on profile type.
        """
        user = request.user
        profile = user.profile
        
        # Choose serializer based on profile type
        if profile.profile_type == 'Candidate':
            serializer = CandidateProfileSerializer(profile)
        elif profile.profile_type == 'Employer':
            serializer = EmployerProfileSerializer(profile)
        else:
            # Default to basic profile serializer
            serializer = UserProfileSerializer(profile)
        
        # Log access in audit
        AuthAuditLog.objects.create(
            user=user,
            action='USER_INFO_ACCESS',
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT'),
            status='SUCCESS',
            details={'profile_type': profile.profile_type}
        )
        
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def patch(self, request):
        """
        Update the current user's profile.
        """
        user = request.user
        profile = user.profile
        
        # Choose serializer based on profile type
        if profile.profile_type == 'Candidate':
            serializer = CandidateProfileSerializer(profile, data=request.data, partial=True)
        elif profile.profile_type == 'Employer':
            serializer = EmployerProfileSerializer(profile, data=request.data, partial=True)
        else:
            # Default to basic profile serializer
            serializer = UserProfileSerializer(profile, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            
            # Log update in audit
            AuthAuditLog.objects.create(
                user=user,
                action='USER_INFO_UPDATE',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='SUCCESS',
                details={
                    'profile_type': profile.profile_type,
                    'updated_fields': list(request.data.keys())
                }
            )
            
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AvatarUploadView(APIView):
    """
    API endpoint for uploading profile pictures.
    Rate limited to prevent upload-based DoS attacks.
    """
    permission_classes = [IsAuthenticated]
    throttle_classes = [ProfileRateThrottle]
    
    def post(self, request):
        """
        Upload a new profile picture.
        Note: This would normally handle file upload, but 
        implementation depends on specific image storage solution.
        """
        # For now, return a placeholder response
        # In a real implementation, we would:
        # 1. Accept image file upload
        # 2. Process/resize the image
        # 3. Save to storage (S3, local filesystem, etc.)
        # 4. Update the user profile with the image URL
        
        return Response({
            'message': 'Avatar upload functionality not yet implemented',
            'status': 'pending'
        }, status=status.HTTP_501_NOT_IMPLEMENTED)


class CandidateProfileView(APIView):
    """
    API endpoint for managing candidate-specific profile details.
    Rate limited to prevent abuse of profile updates.
    """
    permission_classes = [IsAuthenticated]
    throttle_classes = [ProfileRateThrottle]
    
    def get(self, request):
        """
        Get the candidate profile for the current user.
        """
        user = request.user
        profile = user.profile
        
        # Verify this is a candidate profile
        if profile.profile_type != 'Candidate':
            return Response({
                'error': 'This endpoint is only available for Candidate profiles'
            }, status=status.HTTP_403_FORBIDDEN)
        
        serializer = CandidateProfileSerializer(profile)
        
        # Log access
        AuthAuditLog.objects.create(
            user=user,
            action='USER_INFO_ACCESS',
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT'),
            status='SUCCESS',
            details={'endpoint': 'candidate_profile'}
        )
        
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def patch(self, request):
        """
        Update candidate-specific profile fields.
        """
        user = request.user
        profile = user.profile
        
        # Verify this is a candidate profile
        if profile.profile_type != 'Candidate':
            return Response({
                'error': 'This endpoint is only available for Candidate profiles'
            }, status=status.HTTP_403_FORBIDDEN)
        
        serializer = CandidateProfileSerializer(profile, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            
            # Log update
            AuthAuditLog.objects.create(
                user=user,
                action='USER_INFO_UPDATE',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='SUCCESS',
                details={
                    'endpoint': 'candidate_profile',
                    'updated_fields': list(request.data.keys())
                }
            )
            
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EmployerProfileView(APIView):
    """
    API endpoint for managing employer-specific profile details.
    Rate limited to prevent abuse of profile updates.
    """
    permission_classes = [IsAuthenticated]
    throttle_classes = [ProfileRateThrottle]
    
    def get(self, request):
        """
        Get the employer profile for the current user.
        """
        user = request.user
        profile = user.profile
        
        # Verify this is an employer profile
        if profile.profile_type != 'Employer':
            return Response({
                'error': 'This endpoint is only available for Employer profiles'
            }, status=status.HTTP_403_FORBIDDEN)
        
        serializer = EmployerProfileSerializer(profile)
        
        # Log access
        AuthAuditLog.objects.create(
            user=user,
            action='USER_INFO_ACCESS',
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT'),
            status='SUCCESS',
            details={'endpoint': 'employer_profile'}
        )
        
        return Response(serializer.data, status=status.HTTP_200_OK)
    
    def patch(self, request):
        """
        Update employer-specific profile fields.
        """
        user = request.user
        profile = user.profile
        
        # Verify this is an employer profile
        if profile.profile_type != 'Employer':
            return Response({
                'error': 'This endpoint is only available for Employer profiles'
            }, status=status.HTTP_403_FORBIDDEN)
        
        serializer = EmployerProfileSerializer(profile, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            
            # Log update
            AuthAuditLog.objects.create(
                user=user,
                action='USER_INFO_UPDATE',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='SUCCESS',
                details={
                    'endpoint': 'employer_profile',
                    'updated_fields': list(request.data.keys())
                }
            )
            
            return Response(serializer.data, status=status.HTTP_200_OK)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class UpdateEmailView(APIView):
    """
    API endpoint for initiating an email address change.
    Sends a verification code to the new email address.
    Rate limited to prevent email flooding and abuse.
    """
    permission_classes = [IsAuthenticated]
    throttle_classes = [EmailChangeRateThrottle]
    
    def post(self, request):
        """
        Initiate email change process by sending verification code to new email.
        """
        user = request.user
        new_email = request.data.get('new_email')
        
        # Validate required fields
        if not new_email:
            return Response({
                'error': 'New email address is required'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Check that new email is different from current email
        if new_email == user.email:
            return Response({
                'error': 'New email must be different from current email'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Check if email is already in use by another account
        if User.objects.filter(email=new_email).exists():
            return Response({
                'error': 'This email is already associated with another account'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        # Generate verification code
        verification_code = generate_verification_code(6)
        expires_at = timezone.now() + timedelta(hours=24)
        
        # Invalidate any existing email change verification tokens
        AuthToken.objects.filter(
            user=user,
            token_type='EmailChange',
            is_used=False
        ).update(is_used=True, used_at=timezone.now())
        
        # Store token with new email in details
        AuthToken.objects.create(
            user=user,
            token=verification_code,
            expires_at=expires_at,
            token_type='EmailChange',
            client_ip=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT'),
            details={'new_email': new_email}
        )
        
        # Send verification email to the new address
        ip_address = request.META.get('REMOTE_ADDR')
        user_agent = request.META.get('HTTP_USER_AGENT')
        send_email_change_verification(user, new_email, verification_code, ip_address, user_agent)
        
        # Log email change request
        AuthAuditLog.objects.create(
            user=user,
            action='EMAIL_CHANGE_REQUEST',
            ip_address=ip_address,
            user_agent=user_agent,
            status='EMAIL_SENT',
            details={
                'current_email': user.email,
                'new_email': new_email
            }
        )
        
        return Response({
            'message': 'Verification code sent to new email address'
        }, status=status.HTTP_200_OK)


class VerifyEmailChangeView(APIView):
    """
    API endpoint for verifying and finalizing an email address change.
    Rate limited to prevent brute force attempts on verification codes.
    """
    permission_classes = [IsAuthenticated]
    throttle_classes = [EmailChangeRateThrottle]
    
    def post(self, request):
        """
        Verify the code and update the user's email address if valid.
        """
        user = request.user
        code = request.data.get('code')
        
        if not code:
            return Response({
                'error': 'Verification code is required'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            # Find token in database
            auth_token = AuthToken.objects.get(
                user=user,
                token=code,
                token_type='EmailChange',
                is_used=False,
                expires_at__gt=timezone.now()
            )
            
            # Get new email from token details
            new_email = auth_token.details.get('new_email')
            if not new_email:
                return Response({
                    'error': 'Invalid token - missing email information'
                }, status=status.HTTP_400_BAD_REQUEST)
            
            # Check again that the email is not in use (in case someone registered with it)
            if User.objects.filter(email=new_email).exists():
                return Response({
                    'error': 'This email is now associated with another account'
                }, status=status.HTTP_400_BAD_REQUEST)
            
            # Store old email for audit
            old_email = user.email
            
            # Update user's email
            user.email = new_email
            user.save()
            
            # Mark token as used
            auth_token.is_used = True
            auth_token.used_at = timezone.now()
            auth_token.save()
            
            # Log email change
            AuthAuditLog.objects.create(
                user=user,
                action='EMAIL_CHANGE',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='SUCCESS',
                details={
                    'old_email': old_email,
                    'new_email': new_email
                }
            )
            
            return Response({
                'message': 'Email address updated successfully',
                'new_email': new_email
            }, status=status.HTTP_200_OK)
            
        except AuthToken.DoesNotExist:
            # Log failure
            AuthAuditLog.objects.create(
                user=user,
                action='EMAIL_CHANGE_FAILED',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='INVALID_CODE',
                details={'attempted_code': code}
            )
            
            return Response({
                'error': 'Invalid or expired verification code'
            }, status=status.HTTP_400_BAD_REQUEST)