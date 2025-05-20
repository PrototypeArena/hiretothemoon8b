from django.contrib import admin
from .models import AnalysisType, AnalysisRequest, AnalysisResult, Document


@admin.register(AnalysisType)
class AnalysisTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'component_type', 'analysis_level', 'perspective', 'credit_cost', 'is_active')
    list_filter = ('component_type', 'analysis_level', 'perspective', 'is_active')
    search_fields = ('name', 'description', 'slug')
    prepopulated_fields = {'slug': ('name',)}
    fieldsets = (
        (None, {
            'fields': ('name', 'slug', 'description', 'component_type')
        }),
        ('Classification', {
            'fields': ('analysis_level', 'perspective', 'is_active')
        }),
        ('Configuration', {
            'fields': ('credit_cost', 'prompt_template')
        }),
    )


class AnalysisResultInline(admin.TabularInline):
    model = AnalysisResult
    extra = 0
    readonly_fields = ('id', 'analysis_type', 'status', 'score', 'created_at', 'completed_at')
    fields = ('id', 'analysis_type', 'status', 'score', 'created_at', 'completed_at')
    can_delete = False
    max_num = 0
    show_change_link = True


@admin.register(AnalysisRequest)
class AnalysisRequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'analysis_level', 'perspective', 'status', 'created_at', 'completed_at')
    list_filter = ('status', 'analysis_level', 'perspective', 'created_at')
    search_fields = ('id', 'user__email', 'job_description')
    readonly_fields = ('id', 'created_at', 'updated_at', 'started_at', 'completed_at', 'overall_score')
    inlines = [AnalysisResultInline]
    fieldsets = (
        (None, {
            'fields': ('id', 'user', 'analysis_level', 'perspective', 'status')
        }),
        ('Content', {
            'fields': ('resume_text', 'job_description', 'resume_file')
        }),
        ('Credit Information', {
            'fields': ('credit_cost', 'credit_reservation')
        }),
        ('Timing', {
            'fields': ('created_at', 'updated_at', 'started_at', 'completed_at')
        }),
        ('Task Information', {
            'fields': ('task_id', 'error_message')
        }),
        ('Results', {
            'fields': ('overall_score', 'summary')
        }),
    )
    
    def has_add_permission(self, request):
        # Prevent adding analysis requests through admin
        return False


@admin.register(AnalysisResult)
class AnalysisResultAdmin(admin.ModelAdmin):
    list_display = ('id', 'request', 'analysis_type', 'status', 'score', 'created_at', 'completed_at')
    list_filter = ('status', 'analysis_type', 'created_at')
    search_fields = ('id', 'request__id', 'request__user__email')
    readonly_fields = ('id', 'request', 'analysis_type', 'created_at', 'updated_at', 'started_at', 'completed_at', 'token_count', 'processing_time')
    fieldsets = (
        (None, {
            'fields': ('id', 'request', 'analysis_type', 'status', 'progress')
        }),
        ('Result Data', {
            'fields': ('score', 'result_data', 'error_message')
        }),
        ('Task Information', {
            'fields': ('task_id',)
        }),
        ('Timing', {
            'fields': ('created_at', 'updated_at', 'started_at', 'completed_at')
        }),
        ('Performance Metrics', {
            'fields': ('token_count', 'processing_time')
        }),
    )
    
    def has_add_permission(self, request):
        # Prevent adding analysis results through admin
        return False


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'document_type', 'user', 'file_name', 'created_at', 'is_saved')
    list_filter = ('document_type', 'is_saved', 'created_at')
    search_fields = ('id', 'title', 'user__email', 'content', 'file_name')
    readonly_fields = ('id', 'created_at', 'updated_at')
    fieldsets = (
        (None, {
            'fields': ('id', 'user', 'title', 'document_type', 'is_saved')
        }),
        ('Content', {
            'fields': ('content', 'file', 'file_name')
        }),
        ('Metadata', {
            'fields': ('file_size', 'content_type', 'word_count', 'page_count', 'metadata')
        }),
        ('Timing', {
            'fields': ('created_at', 'updated_at')
        }),
    )