from django.db import models
from django.conf import settings


class AuthToken(models.Model):
    """
    Tokens for authentication, password reset, and email verification.
    Matches the 'auth_tokens' table in the database schema.
    """
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='auth_tokens')
    token = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    expires_at = models.DateTimeField()
    token_type = models.CharField(
        max_length=20,
        choices=[
            ('Refresh', 'Refresh'),
            ('Reset', 'Reset'),
            ('EmailVerification', 'EmailVerification'),
            ('EmailChange', 'EmailChange')
        ]
    )
    # IMPORTANT: Always explicitly set this field (even to None) in AuthToken.objects.create() calls
    # Otherwise, Django ORM can cause "column details does not exist" errors when the field is added via migration
    details = models.JSONField(null=True, blank=True)
    is_used = models.BooleanField(default=False)
    used_at = models.DateTimeField(null=True, blank=True)
    client_ip = models.CharField(max_length=45, null=True, blank=True)
    user_agent = models.TextField(null=True, blank=True)

    class Meta:
        db_table = 'auth_tokens'  # Match existing table name
        indexes = [
            models.Index(fields=['expires_at'], name='idx_token_expiration'),
            models.Index(fields=['user', 'token_type', 'is_used'], name='idx_token_lookup'),
        ]
        constraints = [
            models.UniqueConstraint(
                fields=['user', 'token_type'],
                condition=models.Q(is_used=False),
                name='idx_unique_unused_token_type'
            )
        ]