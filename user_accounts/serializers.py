from rest_framework import serializers
from .models import User, UserProfile


class UserProfileSerializer(serializers.ModelSerializer):
    """
    Serializer for common profile information across all user types.
    """
    class Meta:
        model = UserProfile
        fields = [
            'full_name', 'profile_type', 'phone_number', 'profile_picture_url',
            'notification_email', 'notification_sms', 'timezone', 'language_preference'
        ]
        read_only_fields = ['profile_type']  # Prevent changing profile type


class CandidateProfileSerializer(serializers.ModelSerializer):
    """
    Serializer for Candidate-specific profile information.
    Includes both common profile fields and candidate-specific fields.
    """
    class Meta:
        model = UserProfile
        fields = [
            # Common fields
            'full_name', 'profile_type', 'phone_number', 'profile_picture_url',
            'notification_email', 'notification_sms', 'timezone', 'language_preference',
            # Candidate-specific fields
            'resume_url', 'current_position', 'years_experience', 'education_level', 'skills'
        ]
        read_only_fields = ['profile_type']  # Prevent changing profile type


class EmployerProfileSerializer(serializers.ModelSerializer):
    """
    Serializer for Employer-specific profile information.
    Includes both common profile fields and employer-specific fields.
    """
    class Meta:
        model = UserProfile
        fields = [
            # Common fields
            'full_name', 'profile_type', 'phone_number', 'profile_picture_url',
            'notification_email', 'notification_sms', 'timezone', 'language_preference',
            # Employer-specific fields
            'company_name', 'company_size', 'company_industry', 'company_website', 'hiring_roles'
        ]
        read_only_fields = ['profile_type']  # Prevent changing profile type


class UserDetailSerializer(serializers.ModelSerializer):
    """
    Serializer for detailed user information including profile.
    Used for the 'me' endpoint.
    """
    profile = UserProfileSerializer(read_only=True)
    
    class Meta:
        model = User
        fields = [
            'id', 'email', 'email_verified', 'created_at', 'last_login',
            'is_active', 'account_status', 'subscription_status', 'terms_accepted', 'profile'
        ]
        read_only_fields = [
            'id', 'email', 'email_verified', 'created_at', 'last_login',
            'is_active', 'account_status', 'subscription_status'
        ]


class UserRegistrationSerializer(serializers.ModelSerializer):
    """
    Serializer for user registration.
    Includes fields for both User and UserProfile.
    """
    full_name = serializers.CharField(max_length=150, required=True, write_only=True)
    profile_type = serializers.ChoiceField(
        choices=['Candidate', 'Employer', 'Premium'],
        required=True,
        write_only=True
    )

    class Meta:
        model = User
        fields = ['email', 'password', 'full_name', 'profile_type']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def validate_email(self, value):
        # Check if email already exists
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("A user with this email already exists.")
        return value

    def create(self, validated_data):
        # Extract profile data
        full_name = validated_data.pop('full_name')
        profile_type = validated_data.pop('profile_type')

        # Create user
        user = User.objects.create_user(**validated_data)

        # Create user profile
        UserProfile.objects.create(
            user=user,
            full_name=full_name,
            profile_type=profile_type
        )

        return user