from rest_framework import serializers
from .models import AuthAuditLog


class AuthAuditLogSerializer(serializers.ModelSerializer):
    """
    Serializer for AuthAuditLog model.
    Used for returning activity logs to users.
    """
    class Meta:
        model = AuthAuditLog
        fields = [
            'id', 'action', 'ip_address', 'user_agent', 
            'created_at', 'status', 'details'
        ]
        read_only_fields = fields  # All fields are read-only