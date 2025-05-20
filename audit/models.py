from django.db import models
from django.conf import settings


class AuthAuditLog(models.Model):
    """
    Audit logging for authentication events.
    Matches the 'auth_audit_log' table in the database schema.
    """
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        related_name='audit_logs'
    )
    ACTION_CHOICES = [
        ('LOGIN', 'LOGIN'),
        ('LOGIN_FAILED', 'LOGIN_FAILED'),
        ('LOGOUT', 'LOGOUT'),
        ('LOGOUT_ALL', 'LOGOUT_ALL'),
        ('PASSWORD_RESET_REQUEST', 'PASSWORD_RESET_REQUEST'),
        ('PASSWORD_RESET', 'PASSWORD_RESET'),
        ('PASSWORD_RESET_FAILED', 'PASSWORD_RESET_FAILED'),
        ('PASSWORD_CHANGE', 'PASSWORD_CHANGE'),
        ('PASSWORD_CHANGE_FAILED', 'PASSWORD_CHANGE_FAILED'),
        ('REGISTER', 'REGISTER'),
        ('EMAIL_VERIFY', 'EMAIL_VERIFY'),
        ('RESEND_VERIFICATION', 'RESEND_VERIFICATION'),
        ('TOKEN_REFRESH', 'TOKEN_REFRESH'),
        ('TOKEN_REFRESH_FAILED', 'TOKEN_REFRESH_FAILED'),
        ('ACCOUNT_LOCK', 'ACCOUNT_LOCK'),
        ('USER_INFO_ACCESS', 'USER_INFO_ACCESS'),
        ('USER_INFO_UPDATE', 'USER_INFO_UPDATE'),
        ('ACCEPT_TERMS', 'ACCEPT_TERMS'),
        ('EMAIL_CHANGE_REQUEST', 'EMAIL_CHANGE_REQUEST'),
        ('EMAIL_CHANGE', 'EMAIL_CHANGE'),
        ('EMAIL_CHANGE_FAILED', 'EMAIL_CHANGE_FAILED'),
        ('ACTIVITY_LOG_ACCESS', 'ACTIVITY_LOG_ACCESS'),
        ('ACTIVITY_SUMMARY_ACCESS', 'ACTIVITY_SUMMARY_ACCESS'),
    ]
    action = models.CharField(max_length=50, choices=ACTION_CHOICES)
    ip_address = models.CharField(max_length=45, null=True, blank=True)
    user_agent = models.TextField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    STATUS_CHOICES = [
        ('SUCCESS', 'SUCCESS'),
        ('FAILED', 'FAILED'),
        ('ATTEMPT_FAILED', 'ATTEMPT_FAILED'),
        ('ACCOUNT_LOCKED', 'ACCOUNT_LOCKED'),
        ('TOKEN_INVALID', 'TOKEN_INVALID'),
        ('TOKEN_EXPIRED', 'TOKEN_EXPIRED'),
        ('TOKEN_NOT_FOUND', 'TOKEN_NOT_FOUND'),
        ('USER_NOT_FOUND', 'USER_NOT_FOUND'),
        ('INVALID_CODE', 'INVALID_CODE'),
        ('INVALID_CURRENT_PASSWORD', 'INVALID_CURRENT_PASSWORD'),
        ('EMAIL_SENT', 'EMAIL_SENT'),
    ]
    status = models.CharField(max_length=30, choices=STATUS_CHOICES)
    details = models.JSONField(null=True, blank=True)

    class Meta:
        db_table = 'auth_audit_log'  # Match existing table name
        indexes = [
            models.Index(fields=['-created_at'], name='idx_audit_log_timestamp'),
            models.Index(fields=['user', 'action'], name='idx_audit_log_user_action'),
        ]