from rest_framework import serializers
from django.core.validators import MinLengthValidator, MaxLengthValidator
from django.conf import settings
from django.utils.translation import gettext_lazy as _
from uuid import UUID

from .models import AnalysisType, AnalysisRequest, AnalysisResult, Document


class DocumentSerializer(serializers.ModelSerializer):
    """
    Serializer for the Document model.
    """
    file_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Document
        fields = [
            'id', 'title', 'document_type', 'content', 'file', 'file_url',
            'file_name', 'file_size', 'content_type', 'word_count',
            'page_count', 'metadata', 'created_at', 'is_saved'
        ]
        read_only_fields = [
            'id', 'file_url', 'file_size', 'content_type', 'word_count',
            'page_count', 'metadata', 'created_at'
        ]
    
    def get_file_url(self, obj):
        if obj.file:
            return obj.file.url
        return None


class SavedDocumentSerializer(serializers.ModelSerializer):
    """
    Serializer for listing saved documents.
    """
    file_url = serializers.SerializerMethodField()
    
    class Meta:
        model = Document
        fields = [
            'id', 'title', 'document_type', 'file_url',
            'file_name', 'created_at', 'word_count', 'page_count'
        ]
        read_only_fields = fields
    
    def get_file_url(self, obj):
        if obj.file:
            return obj.file.url
        return None


class ResumeUploadSerializer(serializers.Serializer):
    """
    Serializer for resume file upload.
    
    NOTE: Only PDF files are accepted. The system does not extract text from
    the PDF; it only validates the file size and page count.
    """
    file = serializers.FileField(
        required=True,
        help_text=_("PDF file only. The file will be validated for size and page count.")
    )
    title = serializers.CharField(required=False, max_length=255)
    save_for_future = serializers.BooleanField(required=False, default=False)
    
    def validate_file(self, value):
        """
        Validate that the file has a PDF extension.
        More detailed validation is done in the file processing pipeline.
        """
        if not value.name.lower().endswith('.pdf'):
            raise serializers.ValidationError(
                _("Only PDF files are accepted. Please upload a file with .pdf extension.")
            )
        return value


class JobDescriptionSerializer(serializers.Serializer):
    """
    Serializer for job description submission.
    """
    text = serializers.CharField(
        required=True, 
        validators=[
            MinLengthValidator(
                getattr(settings, 'ANALYSIS_SETTINGS', {}).get('MIN_JD_LENGTH', 1000)
            ),
            MaxLengthValidator(
                getattr(settings, 'ANALYSIS_SETTINGS', {}).get('MAX_JD_LENGTH', 10000)
            )
        ]
    )
    title = serializers.CharField(required=False, max_length=255)
    save_for_future = serializers.BooleanField(required=False, default=False)


class AnalysisTypeSerializer(serializers.ModelSerializer):
    """
    Serializer for the AnalysisType model.
    """
    class Meta:
        model = AnalysisType
        fields = [
            'id', 'name', 'slug', 'description', 'component_type',
            'analysis_level', 'perspective', 'credit_cost'
        ]
        read_only_fields = fields


class AnalysisResultSerializer(serializers.ModelSerializer):
    """
    Serializer for the AnalysisResult model.
    """
    analysis_type = AnalysisTypeSerializer(read_only=True)
    duration = serializers.SerializerMethodField()
    
    class Meta:
        model = AnalysisResult
        fields = [
            'id', 'analysis_type', 'status', 'progress', 'score',
            'result_data', 'created_at', 'updated_at', 'started_at',
            'completed_at', 'token_count', 'processing_time', 'duration'
        ]
        read_only_fields = fields
    
    def get_duration(self, obj):
        return obj.duration


class AnalysisRequestSerializer(serializers.ModelSerializer):
    """
    Serializer for the AnalysisRequest model.
    """
    results = AnalysisResultSerializer(many=True, read_only=True)
    duration = serializers.SerializerMethodField()
    completed_components = serializers.SerializerMethodField()
    total_components = serializers.SerializerMethodField()
    
    class Meta:
        model = AnalysisRequest
        fields = [
            'id', 'analysis_level', 'perspective', 'status',
            'created_at', 'updated_at', 'started_at', 'completed_at',
            'overall_score', 'summary', 'credit_cost', 'results',
            'duration', 'completed_components', 'total_components'
        ]
        read_only_fields = fields
    
    def get_duration(self, obj):
        return obj.duration
    
    def get_completed_components(self, obj):
        return obj.completed_component_count
    
    def get_total_components(self, obj):
        return obj.component_count


class AnalysisRequestListSerializer(serializers.ModelSerializer):
    """
    Serializer for listing analysis requests.
    """
    duration = serializers.SerializerMethodField()
    completed_components = serializers.SerializerMethodField()
    total_components = serializers.SerializerMethodField()
    progress_percentage = serializers.SerializerMethodField()
    job_description_preview = serializers.SerializerMethodField()
    resume_preview = serializers.SerializerMethodField()
    top_components = serializers.SerializerMethodField()
    
    class Meta:
        model = AnalysisRequest
        fields = [
            'id', 'analysis_level', 'perspective', 'status',
            'created_at', 'started_at', 'completed_at', 'overall_score',
            'duration', 'completed_components', 'total_components',
            'progress_percentage', 'summary', 'job_description_preview',
            'resume_preview', 'top_components', 'credit_cost'
        ]
        read_only_fields = fields
    
    def get_duration(self, obj):
        return obj.duration
    
    def get_completed_components(self, obj):
        return obj.completed_component_count
    
    def get_total_components(self, obj):
        return obj.component_count
    
    def get_progress_percentage(self, obj):
        """
        Calculate the progress percentage of the analysis.
        """
        if obj.total_components == 0:
            return 0
        return int((obj.completed_component_count / obj.component_count) * 100)
    
    def get_job_description_preview(self, obj):
        """
        Return a short preview of the job description.
        """
        if not obj.job_description:
            return None
        
        # Return the first 100 characters of the job description
        preview = obj.job_description.strip()[:100]
        if len(obj.job_description) > 100:
            preview += '...'
        return preview
    
    def get_resume_preview(self, obj):
        """
        Return a short preview of the resume text.
        """
        if not obj.resume_text:
            return None
        
        # Return the first 100 characters of the resume
        preview = obj.resume_text.strip()[:100]
        if len(obj.resume_text) > 100:
            preview += '...'
        return preview
    
    def get_top_components(self, obj):
        """
        Return the top scoring components for this analysis.
        Only applicable for deep analyses and completed analyses.
        """
        if obj.analysis_level != 'deep' or obj.status != 'completed':
            return None
        
        # Get the top 3 components by score
        top_results = obj.results.filter(
            status='completed', 
            score__isnull=False
        ).order_by('-score')[:3]
        
        # Format the results
        top_data = []
        for result in top_results:
            top_data.append({
                'component': result.analysis_type.component_type,
                'name': result.analysis_type.name,
                'score': result.score
            })
            
        return top_data


class AnalysisRequestCreateSerializer(serializers.Serializer):
    """
    Serializer for creating a new analysis request.
    """
    analysis_level = serializers.ChoiceField(
        choices=AnalysisRequest.ANALYSIS_LEVEL_CHOICES,
        required=True
    )
    resume_id = serializers.UUIDField(
        required=False,
        help_text=_("UUID of a previously uploaded resume")
    )
    resume_file = serializers.FileField(
        required=False,
        help_text=_("Resume file to upload for analysis")
    )
    job_description_id = serializers.UUIDField(
        required=False,
        help_text=_("UUID of a previously submitted job description")
    )
    job_description_text = serializers.CharField(
        required=False,
        validators=[
            MinLengthValidator(
                getattr(settings, 'ANALYSIS_SETTINGS', {}).get('MIN_JD_LENGTH', 1000)
            ),
            MaxLengthValidator(
                getattr(settings, 'ANALYSIS_SETTINGS', {}).get('MAX_JD_LENGTH', 10000)
            )
        ],
        help_text=_("Job description text for analysis")
    )
    save_documents = serializers.BooleanField(
        default=False,
        help_text=_("Whether to save the documents for future use")
    )
    
    def validate(self, data):
        """
        Validate the request data.
        Ensure that either resume_id or resume_file is provided,
        and either job_description_id or job_description_text is provided.
        """
        # Check resume inputs
        if not data.get('resume_id') and not data.get('resume_file'):
            raise serializers.ValidationError(
                _("Either resume_id or resume_file must be provided")
            )
        
        if data.get('resume_id') and data.get('resume_file'):
            raise serializers.ValidationError(
                _("Please provide either resume_id or resume_file, not both")
            )
            
        # Check job description inputs
        if not data.get('job_description_id') and not data.get('job_description_text'):
            raise serializers.ValidationError(
                _("Either job_description_id or job_description_text must be provided")
            )
            
        if data.get('job_description_id') and data.get('job_description_text'):
            raise serializers.ValidationError(
                _("Please provide either job_description_id or job_description_text, not both")
            )
            
        return data