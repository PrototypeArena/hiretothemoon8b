import uuid
from django.db import models
from django.conf import settings
from django.utils import timezone
from django.contrib.postgres.fields import JSONField


class AnalysisType(models.Model):
    """
    Defines the types of analyses available in the system.
    This model acts as a reference table for different analysis types.
    """
    PERSPECTIVE_CHOICES = [
        ('candidate', 'Candidate'),
        ('employer', 'Employer'),
        ('both', 'Both')
    ]
    
    COMPONENT_TYPE_CHOICES = [
        ('profile', 'Profile'),            # Comprehensive overview of match quality
        ('skills', 'Skills'),              # Technical, soft, and transferable skills
        ('experience', 'Experience'),      # Work history relevance and achievements
        ('culture', 'Culture'),            # Cultural alignment and workplace preferences
        ('performance', 'Performance'),    # Potential job performance prediction
        ('education', 'Education'),        # Educational qualification assessment
        ('salary', 'Salary'),              # Compensation expectation analysis
        ('turnover', 'Turnover'),          # Retention risk evaluation
        ('agility', 'Agility'),            # Adaptability assessment
        ('alignment', 'Alignment')         # Overall alignment between candidate and job
    ]
    
    ANALYSIS_LEVEL_CHOICES = [
        ('essential', 'Essential Analysis'),  # Basic analysis (1 credit)
        ('deep', 'Deep Analysis')             # Comprehensive analysis (5 credits)
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=50)
    slug = models.SlugField(max_length=50, unique=True)
    description = models.TextField()
    component_type = models.CharField(max_length=20, choices=COMPONENT_TYPE_CHOICES)
    analysis_level = models.CharField(max_length=20, choices=ANALYSIS_LEVEL_CHOICES)
    perspective = models.CharField(max_length=20, choices=PERSPECTIVE_CHOICES)
    is_active = models.BooleanField(default=True)
    credit_cost = models.PositiveSmallIntegerField(default=1)
    prompt_template = models.CharField(max_length=255, help_text="Path to the prompt template file")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'analysis_types'
        ordering = ['name']
        indexes = [
            models.Index(fields=['slug']),
            models.Index(fields=['component_type']),
            models.Index(fields=['analysis_level']),
            models.Index(fields=['perspective']),
            models.Index(fields=['is_active']),
        ]
    
    def __str__(self):
        return f"{self.name} ({self.get_analysis_level_display()}, {self.get_perspective_display()})"


class AnalysisRequest(models.Model):
    """
    Master record for an analysis request.
    Represents a user's request to analyze a resume against a job description.
    """
    STATUS_CHOICES = [
        ('pending', 'Pending'),           # Request is created but processing has not started
        ('processing', 'Processing'),     # Analysis is currently being processed
        ('completed', 'Completed'),       # Analysis is successfully completed
        ('failed', 'Failed'),             # Analysis failed to complete
        ('cancelled', 'Cancelled')        # Analysis was cancelled by the user
    ]
    
    ANALYSIS_LEVEL_CHOICES = [
        ('essential', 'Essential Analysis'),  # Basic analysis (1 credit)
        ('deep', 'Deep Analysis')             # Comprehensive analysis (5 credits)
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='analysis_requests'
    )
    
    # Analysis details
    analysis_level = models.CharField(max_length=20, choices=ANALYSIS_LEVEL_CHOICES)
    perspective = models.CharField(max_length=20, choices=AnalysisType.PERSPECTIVE_CHOICES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Resume and job description
    resume_text = models.TextField()
    job_description = models.TextField()
    resume_file = models.FileField(upload_to='resumes/%Y/%m/%d/', null=True, blank=True)
    
    # Credit tracking
    credit_cost = models.PositiveSmallIntegerField()
    credit_reservation = models.UUIDField(null=True, blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    # Task tracking
    task_id = models.CharField(max_length=100, null=True, blank=True)
    error_message = models.TextField(null=True, blank=True)
    
    # Results summary
    overall_score = models.FloatField(null=True, blank=True)
    summary = models.TextField(null=True, blank=True)
    
    class Meta:
        db_table = 'analysis_requests'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['status']),
            models.Index(fields=['analysis_level']),
            models.Index(fields=['perspective']),
            models.Index(fields=['created_at']),
            models.Index(fields=['task_id']),
        ]
    
    def __str__(self):
        return f"{self.get_analysis_level_display()} by {self.user.email} ({self.status})"
    
    @property
    def is_complete(self):
        return self.status == 'completed'
    
    @property
    def duration(self):
        """Return the duration of the analysis in seconds, if completed"""
        if self.started_at and self.completed_at:
            return (self.completed_at - self.started_at).total_seconds()
        return None
    
    @property
    def component_count(self):
        """Return the number of analysis components"""
        return self.results.count()
    
    @property
    def completed_component_count(self):
        """Return the number of completed analysis components"""
        return self.results.filter(status='completed').count()


class AnalysisResult(models.Model):
    """
    Individual analysis component result.
    Each AnalysisRequest can have multiple AnalysisResults, one for each component.
    """
    STATUS_CHOICES = [
        ('pending', 'Pending'),           # Result is not yet available
        ('processing', 'Processing'),     # Analysis is currently being processed
        ('completed', 'Completed'),       # Analysis is successfully completed
        ('failed', 'Failed')              # Analysis failed to complete
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    request = models.ForeignKey(
        AnalysisRequest,
        on_delete=models.CASCADE,
        related_name='results'
    )
    analysis_type = models.ForeignKey(
        AnalysisType,
        on_delete=models.PROTECT,
        related_name='results'
    )
    
    # Status and progress
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    progress = models.FloatField(default=0.0)  # 0.0 to 1.0
    error_message = models.TextField(null=True, blank=True)
    
    # Result data
    score = models.FloatField(null=True, blank=True)
    result_data = models.JSONField(default=dict)
    
    # Task tracking
    task_id = models.CharField(max_length=100, null=True, blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    # Model metadata for token count and performance metrics
    token_count = models.PositiveIntegerField(null=True, blank=True)
    processing_time = models.FloatField(null=True, blank=True)  # Time in seconds
    
    class Meta:
        db_table = 'analysis_results'
        ordering = ['analysis_type__name']
        unique_together = ('request', 'analysis_type')
        indexes = [
            models.Index(fields=['request']),
            models.Index(fields=['analysis_type']),
            models.Index(fields=['status']),
            models.Index(fields=['created_at']),
            models.Index(fields=['task_id']),
        ]
    
    def __str__(self):
        return f"{self.analysis_type.name} for {self.request.id} ({self.status})"
    
    @property
    def is_complete(self):
        return self.status == 'completed'
    
    @property
    def duration(self):
        """Return the duration of the analysis in seconds, if completed"""
        if self.started_at and self.completed_at:
            return (self.completed_at - self.started_at).total_seconds()
        return self.processing_time


class Document(models.Model):
    """
    Stores documents like resumes and job descriptions.
    Used for long-term storage and analysis history.
    """
    DOCUMENT_TYPE_CHOICES = [
        ('resume', 'Resume'),
        ('job_description', 'Job Description')
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='documents'
    )
    
    # Document details
    title = models.CharField(max_length=255)
    document_type = models.CharField(max_length=20, choices=DOCUMENT_TYPE_CHOICES)
    content = models.TextField()
    file = models.FileField(upload_to='documents/%Y/%m/%d/', null=True, blank=True)
    file_name = models.CharField(max_length=255, null=True, blank=True)
    file_size = models.PositiveIntegerField(null=True, blank=True)  # Size in bytes
    content_type = models.CharField(max_length=100, null=True, blank=True)  # MIME type
    
    # Document metadata
    word_count = models.PositiveIntegerField(null=True, blank=True)
    page_count = models.PositiveSmallIntegerField(null=True, blank=True)
    metadata = models.JSONField(default=dict)
    
    # Timestamps
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Is this document saved for future use?
    is_saved = models.BooleanField(default=False)
    
    class Meta:
        db_table = 'documents'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['document_type']),
            models.Index(fields=['created_at']),
            models.Index(fields=['is_saved']),
        ]
    
    def __str__(self):
        return f"{self.title} ({self.get_document_type_display()})"