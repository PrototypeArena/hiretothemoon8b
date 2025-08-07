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
            'company_name', 'company_website', 'industry', 'company_size', 'hiring_role'
        ]
        read_only_fields = ['profile_type']  # Prevent changing profile type


class UserRegistrationSerializer(serializers.ModelSerializer):
    """
    Serializer for user registration.
    Creates a new user and associated profile.
    """
    profile_type = serializers.ChoiceField(choices=['Candidate', 'Employer', 'Premium'])
    full_name = serializers.CharField(max_length=255, write_only=True)
    
    class Meta:
        model = User
        fields = ['email', 'password', 'profile_type', 'full_name']
        extra_kwargs = {'password': {'write_only': True}}
    
    def validate_email(self, value):
        """
        Validate that the email is not already in use.
        """
        if User.objects.filter(email=value).exists():
            raise serializers.ValidationError("This email is already registered.")
        return value
    
    def create(self, validated_data):
        """
        Create and return a new user with associated profile.
        """
        profile_type = validated_data.pop('profile_type')
        full_name = validated_data.pop('full_name')
        
        # Create user
        user = User.objects.create_user(
            email=validated_data['email'],
            password=validated_data['password']
        )
        
        # Create profile
        UserProfile.objects.create(
            user=user,
            full_name=full_name,
            profile_type=profile_type
        )
        
        return user


class UserDetailSerializer(serializers.ModelSerializer):
    """
    Serializer for user account details.
    Includes profile information.
    """
    profile = UserProfileSerializer()
    
    class Meta:
        model = User
        fields = [
            'id', 'email', 'email_verified', 'is_active', 'date_joined',
            'last_login', 'terms_accepted', 'terms_accepted_at', 'profile'
        ]
        read_only_fields = [
            'id', 'email', 'email_verified', 'is_active', 'date_joined',
            'last_login'
        ]
    
    def update(self, instance, validated_data):
        """
        Update and return user instance.
        Only allows updating terms_accepted field.
        """
        # Only allow updating terms_accepted
        if 'terms_accepted' in validated_data:
            instance.terms_accepted = validated_data['terms_accepted']
            # If accepting terms, set acceptance timestamp
            if instance.terms_accepted:
                instance.terms_accepted_at = serializers.DateTimeField().get_default()
            instance.save()
        
        # Handle profile updates separately - not in this serializer
        return instance


class AvatarUploadSerializer(serializers.Serializer):
    """
    Serializer for avatar image uploads.
    """
    avatar = serializers.ImageField()
    
    def validate_avatar(self, value):
        """
        Validate avatar file size and type.
        """
        # File size validation
        if value.size > 5 * 1024 * 1024:  # 5 MB limit
            raise serializers.ValidationError("Image file too large. Maximum size is 5 MB.")
        
        # Check file type
        valid_extensions = ['jpg', 'jpeg', 'png', 'gif']
        extension = value.name.split('.')[-1].lower()
        if extension not in valid_extensions:
            raise serializers.ValidationError(
                f"Unsupported file extension. Allowed extensions: {', '.join(valid_extensions)}"
            )
        
        return value