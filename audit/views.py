from rest_framework import status, filters
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from rest_framework.pagination import PageNumberPagination
from django.utils import timezone
from django.db.models import Q
from datetime import timedelta

from .models import AuthAuditLog
from .serializers import AuthAuditLogSerializer


class ActivityLogPagination(PageNumberPagination):
    """
    Custom pagination for activity logs.
    """
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100


class ActivityLogListView(APIView):
    """
    API endpoint for listing user activity logs.
    Allows filtering by action, date range, and search by details.
    """
    permission_classes = [IsAuthenticated]
    pagination_class = ActivityLogPagination
    
    def get(self, request):
        """
        Get the activity logs for the current user.
        Supports filtering and pagination.
        """
        user = request.user
        
        # Create base queryset for user's logs
        queryset = AuthAuditLog.objects.filter(user=user).order_by('-created_at')
        
        # Apply filters if provided
        action_filter = request.query_params.get('action')
        if action_filter:
            queryset = queryset.filter(action=action_filter)
        
        status_filter = request.query_params.get('status')
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        
        # Date range filtering
        days = request.query_params.get('days')
        if days:
            try:
                days = int(days)
                start_date = timezone.now() - timedelta(days=days)
                queryset = queryset.filter(created_at__gte=start_date)
            except ValueError:
                pass  # Ignore invalid days parameter
        
        # Custom date range
        start_date = request.query_params.get('start_date')
        end_date = request.query_params.get('end_date')
        
        if start_date:
            try:
                queryset = queryset.filter(created_at__gte=start_date)
            except (ValueError, TypeError):
                pass  # Ignore invalid start_date
                
        if end_date:
            try:
                queryset = queryset.filter(created_at__lte=end_date)
            except (ValueError, TypeError):
                pass  # Ignore invalid end_date
        
        # Apply pagination
        paginator = self.pagination_class()
        result_page = paginator.paginate_queryset(queryset, request)
        
        # Record this access in the audit log
        AuthAuditLog.objects.create(
            user=user,
            action='ACTIVITY_LOG_ACCESS',
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT'),
            status='SUCCESS',
            details={
                'filters': {
                    'action': action_filter,
                    'status': status_filter,
                    'days': days,
                    'start_date': start_date,
                    'end_date': end_date
                }
            }
        )
        
        serializer = AuthAuditLogSerializer(result_page, many=True)
        return paginator.get_paginated_response(serializer.data)


class ActivityLogSummaryView(APIView):
    """
    API endpoint for getting a summary of recent account activity.
    Returns counts of different actions in the past 30 days.
    """
    permission_classes = [IsAuthenticated]
    
    def get(self, request):
        """
        Get summary statistics of recent account activity.
        """
        user = request.user
        
        # Default to last 30 days
        days = request.query_params.get('days', 30)
        try:
            days = int(days)
        except ValueError:
            days = 30
            
        start_date = timezone.now() - timedelta(days=days)
        
        # Get all logs for the user in the date range
        queryset = AuthAuditLog.objects.filter(
            user=user,
            created_at__gte=start_date
        )
        
        # Count by action type
        action_counts = {}
        for log in queryset:
            action = log.action
            if action in action_counts:
                action_counts[action] += 1
            else:
                action_counts[action] = 1
        
        # Get counts for specific security events
        security_events = queryset.filter(
            Q(action='LOGIN_FAILED') | 
            Q(action='PASSWORD_CHANGE') | 
            Q(action='PASSWORD_RESET') |
            Q(action='EMAIL_CHANGE') |
            Q(action='ACCOUNT_LOCK')
        ).count()
        
        # Get last login information
        last_login = queryset.filter(action='LOGIN', status='SUCCESS').order_by('-created_at').first()
        
        # Build response data
        summary = {
            'period_days': days,
            'total_events': queryset.count(),
            'security_events': security_events,
            'action_counts': action_counts,
            'last_login': {
                'timestamp': last_login.created_at if last_login else None,
                'ip_address': last_login.ip_address if last_login else None,
                'user_agent': last_login.user_agent if last_login else None
            } if last_login else None
        }
        
        # Record this access in the audit log
        AuthAuditLog.objects.create(
            user=user,
            action='ACTIVITY_SUMMARY_ACCESS',
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT'),
            status='SUCCESS',
            details={'days': days}
        )
        
        return Response(summary)