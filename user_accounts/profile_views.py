from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.parsers import MultiPartParser, FormParser, JSONParser
from django.conf import settings
import os
import uuid

from .serializers import (
    UserProfileSerializer, CandidateProfileSerializer, EmployerProfileSerializer,
    AvatarUploadSerializer
)
from .models import User
from authentication.throttling import ProfileRateThrottle
from audit.models import AuthAuditLog


class MeView(APIView):
    """
    API endpoint for retrieving and updating the current user's profile.
    """
    permission_classes = [IsAuthenticated]
    throttle_classes = [ProfileRateThrottle]
    
    def get(self, request):
        """Get current user profile"""
        user = request.user
        serializer = UserProfileSerializer(user)
        
        # Log this access
        AuthAuditLog.objects.create(
            user=request.user,
            action='PROFILE_VIEW',
            ip_address=request.META.get('REMOTE_ADDR', ''),
            user_agent=request.META.get('HTTP_USER_AGENT', ''),
            details="User viewed their profile"
        )
        
        return Response(serializer.data)
    
    def patch(self, request):
        """Update current user profile"""
        user = request.user
        serializer = UserProfileSerializer(user, data=request.data, partial=True)
        
        if serializer.is_valid():
            serializer.save()
            
            # Log this update
            AuthAuditLog.objects.create(
                user=request.user,
                action='PROFILE_UPDATE',
                ip_address=request.META.get('REMOTE_ADDR', ''),
                user_agent=request.META.get('HTTP_USER_AGENT', ''),
                details="User updated their profile"
            )
            
            return Response(serializer.data)
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ProfileView(APIView):
    """
    API endpoint for retrieving and updating user profiles.
    Identical to MeView but kept for compatibility.
    """
    permission_classes = [IsAuthenticated]
    throttle_classes = [ProfileRateThrottle]
    
    def get(self, request):
        """Get current user profile"""
        user = request.user
        serializer = UserProfileSerializer(user)
        
        # Log this access
        AuthAuditLog.objects.create(
            user=request.user,
            action='PROFILE_VIEW',
            ip_address=request.META.get('REMOTE_ADDR', ''),
            user_agent=request.META.get('HTTP_USER_AGENT', ''),
            details="User viewed their profile"
        )
        
        return Response(serializer.data)
    
    def put(self, request):
        """Update current user profile (full update)"""
        user = request.user
        serializer = UserProfileSerializer(user, data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            
            # Log this update
            AuthAuditLog.objects.create(
                user=request.user,
                action='PROFILE_UPDATE',
                ip_address=request.META.get('REMOTE_ADDR', ''),
                user_agent=request.META.get('HTTP_USER_AGENT', ''),
                details="User updated their profile"
            )
            
            return Response(serializer.data)
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class AvatarUploadView(APIView):
    """
    API endpoint for uploading user avatar images.
    """
    permission_classes = [IsAuthenticated]
    throttle_classes = [ProfileRateThrottle]
    parser_classes = (MultiPartParser, FormParser)
    
    def post(self, request):
        """Upload avatar image"""
        serializer = AvatarUploadSerializer(data=request.data)
        
        if serializer.is_valid():
            # Get the uploaded file
            avatar = serializer.validated_data['avatar']
            
            # Validate file size
            if avatar.size > settings.MAX_AVATAR_SIZE_BYTES:
                return Response(
                    {'error': f'Avatar image exceeds maximum size of {settings.MAX_AVATAR_SIZE_BYTES // (1024*1024)}MB'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # Generate unique filename
            filename = f"{uuid.uuid4()}{os.path.splitext(avatar.name)[1]}"
            file_path = os.path.join(settings.MEDIA_ROOT, 'avatars', filename)
            
            # Ensure directory exists
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            # Save file
            with open(file_path, 'wb+') as destination:
                for chunk in avatar.chunks():
                    destination.write(chunk)
            
            # Update user's avatar field
            user = request.user
            user.avatar = os.path.join('avatars', filename)
            user.save(update_fields=['avatar'])
            
            # Log this update
            AuthAuditLog.objects.create(
                user=request.user,
                action='AVATAR_UPLOAD',
                ip_address=request.META.get('REMOTE_ADDR', ''),
                user_agent=request.META.get('HTTP_USER_AGENT', ''),
                details="User uploaded a new avatar"
            )
            
            return Response({
                'avatar_url': user.get_avatar_url()
            })
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class CandidateProfileView(APIView):
    """
    API endpoint for retrieving and updating candidate-specific profile fields.
    """
    permission_classes = [IsAuthenticated]
    throttle_classes = [ProfileRateThrottle]
    
    def get(self, request):
        """Get candidate profile"""
        user = request.user
        
        # Verify user is a candidate
        if user.profile_type not in ['Candidate', 'Premium']:
            return Response(
                {'error': 'Only candidate users can access this endpoint'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        serializer = CandidateProfileSerializer(user)
        
        # Log this access
        AuthAuditLog.objects.create(
            user=request.user,
            action='CANDIDATE_PROFILE_VIEW',
            ip_address=request.META.get('REMOTE_ADDR', ''),
            user_agent=request.META.get('HTTP_USER_AGENT', ''),
            details="Candidate viewed their profile"
        )
        
        return Response(serializer.data)
    
    def put(self, request):
        """Update candidate profile"""
        user = request.user
        
        # Verify user is a candidate
        if user.profile_type not in ['Candidate', 'Premium']:
            return Response(
                {'error': 'Only candidate users can access this endpoint'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        serializer = CandidateProfileSerializer(user, data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            
            # Log this update
            AuthAuditLog.objects.create(
                user=request.user,
                action='CANDIDATE_PROFILE_UPDATE',
                ip_address=request.META.get('REMOTE_ADDR', ''),
                user_agent=request.META.get('HTTP_USER_AGENT', ''),
                details="Candidate updated their profile"
            )
            
            return Response(serializer.data)
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class EmployerProfileView(APIView):
    """
    API endpoint for retrieving and updating employer-specific profile fields.
    """
    permission_classes = [IsAuthenticated]
    throttle_classes = [ProfileRateThrottle]
    
    def get(self, request):
        """Get employer profile"""
        user = request.user
        
        # Verify user is an employer
        if user.profile_type not in ['Employer', 'Premium']:
            return Response(
                {'error': 'Only employer users can access this endpoint'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        serializer = EmployerProfileSerializer(user)
        
        # Log this access
        AuthAuditLog.objects.create(
            user=request.user,
            action='EMPLOYER_PROFILE_VIEW',
            ip_address=request.META.get('REMOTE_ADDR', ''),
            user_agent=request.META.get('HTTP_USER_AGENT', ''),
            details="Employer viewed their profile"
        )
        
        return Response(serializer.data)
    
    def put(self, request):
        """Update employer profile"""
        user = request.user
        
        # Verify user is an employer
        if user.profile_type not in ['Employer', 'Premium']:
            return Response(
                {'error': 'Only employer users can access this endpoint'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        serializer = EmployerProfileSerializer(user, data=request.data)
        
        if serializer.is_valid():
            serializer.save()
            
            # Log this update
            AuthAuditLog.objects.create(
                user=request.user,
                action='EMPLOYER_PROFILE_UPDATE',
                ip_address=request.META.get('REMOTE_ADDR', ''),
                user_agent=request.META.get('HTTP_USER_AGENT', ''),
                details="Employer updated their profile"
            )
            
            return Response(serializer.data)
            
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)