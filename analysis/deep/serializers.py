# ====================================================================
# DEEP ANALYSIS SERIALIZERS - ISOLATED FROM ESSENTIAL ANALYSIS
# ====================================================================

from rest_framework import serializers
from django.core.exceptions import ValidationError
from django.conf import settings

from ..models import AnalysisRequest, AnalysisResult
from ..file_processing.validators import validate_resume_file_type, validate_resume_file_size, validate_resume_page_count


class DeepAnalysisRequestCreateSerializer(serializers.Serializer):
    """
    Serializer for creating deep analysis requests.
    
    CRITICAL FIX: Support both direct content and document ID workflows
    
    Validates:
    - Either resume_file OR resume_text OR resume_id must be provided
    - Either job_description OR job_description_id must be provided
    - Job description meets minimum length requirements
    - Resume file format and size if provided
    """
    
    # Resume input options
    resume_file = serializers.FileField(
        required=False,
        help_text="Resume file (PDF or DOCX format, max 30MB)"
    )
    resume_text = serializers.CharField(
        required=False,
        max_length=50000,
        help_text="Resume text content (if no file provided)"
    )
    resume_id = serializers.UUIDField(
        required=False,
        help_text="UUID of a previously uploaded resume document"
    )
    
    # Job description input options
    job_description = serializers.CharField(
        required=False,
        min_length=settings.ANALYSIS_SETTINGS['MIN_JD_LENGTH'],
        max_length=settings.ANALYSIS_SETTINGS['MAX_JD_LENGTH'],
        help_text=f"Job description text (minimum {settings.ANALYSIS_SETTINGS['MIN_JD_LENGTH']} characters)"
    )
    job_description_id = serializers.UUIDField(
        required=False,
        help_text="UUID of a previously uploaded job description document"
    )
    
    def validate(self, data):
        """
        CRITICAL FIX: Validate both direct content and document ID workflows.
        """
        # Validate resume input
        resume_file = data.get('resume_file')
        resume_text = data.get('resume_text')
        resume_id = data.get('resume_id')
        
        resume_inputs = [resume_file, resume_text, resume_id]
        resume_provided = sum(1 for input_val in resume_inputs if input_val)
        
        if resume_provided == 0:
            raise serializers.ValidationError(
                "Must provide either resume_file, resume_text, or resume_id"
            )
        
        if resume_provided > 1:
            raise serializers.ValidationError(
                "Cannot provide multiple resume inputs. Use either resume_file, resume_text, or resume_id"
            )
        
        # Validate job description input
        job_description = data.get('job_description')
        job_description_id = data.get('job_description_id')
        
        if not job_description and not job_description_id:
            raise serializers.ValidationError(
                "Must provide either job_description or job_description_id"
            )
        
        if job_description and job_description_id:
            raise serializers.ValidationError(
                "Cannot provide both job_description and job_description_id. Use either one"
            )
        
        # If resume_file is provided, validate it
        if resume_file:
            try:
                validate_resume_file_type(resume_file)
                validate_resume_file_size(resume_file)
                validate_resume_page_count(resume_file)
            except ValidationError as e:
                raise serializers.ValidationError({
                    'resume_file': str(e)
                })
        
        # If resume_text is provided, ensure it has minimum content
        if resume_text and len(resume_text.strip()) < 100:
            raise serializers.ValidationError({
                'resume_text': 'Resume text must contain at least 100 characters'
            })
        
        # If job_description is provided, it's already validated by the field definition
        # If job_description_id is provided, it will be resolved in the view/service
        
        return data


class DeepAnalysisComponentResultSerializer(serializers.Serializer):
    """
    Serializer for individual deep analysis component results.
    """
    
    id = serializers.UUIDField(read_only=True)
    component_type = serializers.CharField(read_only=True)
    status = serializers.CharField(read_only=True)
    score = serializers.FloatField(read_only=True)
    result_data = serializers.JSONField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    completed_at = serializers.DateTimeField(read_only=True)
    error_message = serializers.CharField(read_only=True)


class DeepAnalysisResultSerializer(serializers.Serializer):
    """
    Serializer for complete deep analysis results.
    
    Returns unified response with all 10 component results.
    """
    
    id = serializers.UUIDField(read_only=True)
    status = serializers.CharField(read_only=True)
    analysis_level = serializers.CharField(read_only=True)
    perspective = serializers.CharField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    completed_at = serializers.DateTimeField(read_only=True)
    overall_score = serializers.FloatField(read_only=True)
    
    # Results organized by component type
    results = serializers.DictField(
        child=DeepAnalysisComponentResultSerializer(),
        read_only=True,
        help_text="Analysis results organized by component type (profile, skills, etc.)"
    )
    
    # Metadata about processing
    metadata = serializers.DictField(
        read_only=True,
        help_text="Processing metadata (total components, progress, etc.)"
    )


class DeepAnalysisHistorySerializer(serializers.Serializer):
    """
    Serializer for deep analysis history items.
    """
    
    id = serializers.UUIDField(read_only=True)
    status = serializers.CharField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    completed_at = serializers.DateTimeField(read_only=True)
    overall_score = serializers.FloatField(read_only=True)
    progress = serializers.FloatField(read_only=True)
    component_count = serializers.IntegerField(read_only=True)
    completed_components = serializers.IntegerField(read_only=True)


class DeepAnalysisSystemStatusSerializer(serializers.Serializer):
    """
    Serializer for system status information (admin only).
    """
    
    validation_task_id = serializers.CharField(read_only=True)
    stats = serializers.DictField(read_only=True)
    timestamp = serializers.DateTimeField(read_only=True)