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
    ESSENTIAL ANALYSIS ONLY.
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
    ESSENTIAL ANALYSIS ONLY.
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
    ESSENTIAL ANALYSIS ONLY.
    """
    duration = serializers.SerializerMethodField()
    completed_components = serializers.SerializerMethodField()
    total_components = serializers.SerializerMethodField()
    progress_percentage = serializers.SerializerMethodField()
    job_description_preview = serializers.SerializerMethodField()

    class Meta:
        model = AnalysisRequest
        fields = [
            'id', 'analysis_level', 'perspective', 'status',
            'created_at', 'started_at', 'completed_at', 'overall_score',
            'duration', 'completed_components', 'total_components',
            'progress_percentage', 'summary', 'job_description_preview',
            'credit_cost'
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
        if obj.component_count == 0:
            return 0
        return int((obj.completed_component_count / obj.component_count) * 100)

    def get_job_description_preview(self, obj):
        """
        Return a short preview of the job description.
        """
        if not obj.job_description:
            return None

        preview = obj.job_description.strip()[:100]
        if len(obj.job_description) > 100:
            preview += '...'
        return preview


class AnalysisRequestCreateSerializer(serializers.Serializer):
    """
    FRONTEND COMPATIBILITY: Serializer supporting BOTH old and new workflows.
    ESSENTIAL ANALYSIS ONLY. All files stored as binary data in database.
    """
    # HARDCODED TO ESSENTIAL ANALYSIS ONLY
    analysis_level = serializers.ChoiceField(
        choices=[('essential', 'Essential Analysis')],  # ONLY ESSENTIAL
        default='essential'
    )
    perspective = serializers.ChoiceField(
        choices=AnalysisType.PERSPECTIVE_CHOICES,
        required=False,
        help_text=_("Analysis perspective (required for Premium users)")
    )
    
    # NEW WORKFLOW: Direct file + text upload
    resume_file = serializers.FileField(
        required=False,
        help_text=_("Resume PDF file for direct analysis (stored as binary data in database)")
    )
    job_description_text = serializers.CharField(
        required=False,
        validators=[
            MinLengthValidator(
                getattr(settings, 'ANALYSIS_SETTINGS', {}).get('MIN_JD_LENGTH', 1000)
            ),
            MaxLengthValidator(
                getattr(settings, 'ANALYSIS_SETTINGS', {}).get('MAX_JD_LENGTH', 100000)
            )
        ],
        help_text=_("Job description text for direct analysis")
    )
    
    # OLD WORKFLOW: Document ID references
    resume_id = serializers.UUIDField(
        required=False,
        help_text=_("UUID of a previously uploaded resume (from /documents/upload/resume/)")
    )
    job_description_id = serializers.UUIDField(
        required=False,
        help_text=_("UUID of a previously uploaded job description (from /documents/upload/job-description/)")
    )

    def validate_analysis_level(self, value):
        """
        Ensure only essential analysis is allowed.
        """
        if value != 'essential':
            raise serializers.ValidationError(
                _("Only essential analysis is currently supported")
            )
        return value

    def validate_resume_file(self, value):
        """
        DATABASE-ONLY STORAGE: Validate resume file for database storage.
        """
        if not value.name.lower().endswith('.pdf'):
            raise serializers.ValidationError(
                _("Only PDF files are accepted. Please upload a file with .pdf extension.")
            )
        return value

    def validate(self, data):
        """
        FRONTEND COMPATIBILITY: Validate BOTH old and new workflow inputs.
        """
        # Force essential analysis
        data['analysis_level'] = 'essential'

        # Check that we have EITHER new workflow OR old workflow inputs
        has_new_workflow = data.get('resume_file') and data.get('job_description_text')
        has_old_workflow = data.get('resume_id') and data.get('job_description_id')
        has_mixed_workflow = (data.get('resume_file') or data.get('job_description_text')) and (data.get('resume_id') or data.get('job_description_id'))

        if has_mixed_workflow:
            raise serializers.ValidationError(
                _("Cannot mix direct uploads (resume_file/job_description_text) with document IDs (resume_id/job_description_id). Use either new workflow or old workflow.")
            )

        if not has_new_workflow and not has_old_workflow:
            raise serializers.ValidationError(
                _("Must provide either: (1) resume_file + job_description_text for direct analysis, or (2) resume_id + job_description_id for document-based analysis")
            )

        return data