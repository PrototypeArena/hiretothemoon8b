from rest_framework import viewsets, permissions, status, mixins
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.pagination import PageNumberPagination
from django.conf import settings
from django.utils import timezone
from django.db import transaction
from django.http import Http404
from django.shortcuts import get_object_or_404
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page

from .throttling import (
    CreditBalanceRateThrottle,
    CreditHistoryRateThrottle,
    CreditPurchaseRateThrottle
)

from .models import CreditTransaction, CreditBalance, CreditReservation
from .serializers import (
    CreditTransactionSerializer, 
    CreditBalanceSerializer, 
    CreditReservationSerializer,
    CreditPackageSerializer,
    CreditPurchaseSerializer,
    CreditStatsSerializer
)
from .services import CreditService
from .utils import get_credit_usage_stats
from .permissions import IsPremiumUser


class StandardResultsSetPagination(PageNumberPagination):
    """
    Standard pagination for transaction history.
    """
    page_size = 20
    page_size_query_param = 'page_size'
    max_page_size = 100


class CreditBalanceView(APIView):
    """
    API endpoint for retrieving a user's credit balance.
    """
    permission_classes = [permissions.IsAuthenticated]
    throttle_classes = [CreditBalanceRateThrottle]
    
    @method_decorator(cache_page(60))  # Cache for 1 minute
    def get(self, request, format=None):
        """
        Get the current user's credit balance.
        
        Returns a detailed breakdown of the user's credit balance, including:
        - Subscription credits (total, used, reserved)
        - Purchased credits (total, used, reserved)
        - Available credits (subscription, purchased, total)
        - Total reserved credits
        
        This endpoint is cached for 1 minute to improve performance.
        """
        try:
            credit_balance = CreditBalance.objects.get(user=request.user)
            serializer = CreditBalanceSerializer(credit_balance)
            return Response(serializer.data)
        except CreditBalance.DoesNotExist:
            # Return empty balance if not found
            return Response({
                'subscription_credits_total': 0,
                'subscription_credits_used': 0,
                'subscription_credits_reserved': 0,
                'purchased_credits_total': 0,
                'purchased_credits_used': 0,
                'purchased_credits_reserved': 0,
                'available_subscription_credits': 0,
                'available_purchased_credits': 0,
                'total_available_credits': 0,
                'total_reserved_credits': 0,
            })


class CreditHistoryView(APIView):
    """
    API endpoint for retrieving a user's credit transaction history.
    """
    permission_classes = [permissions.IsAuthenticated]
    pagination_class = StandardResultsSetPagination
    throttle_classes = [CreditHistoryRateThrottle]
    
    def get(self, request, format=None):
        """
        Get the current user's credit transaction history.
        
        This endpoint provides a paginated list of all credit transactions for the current user.
        Results can be filtered by transaction type, credit source, and date range.
        
        Query Parameters:
        - transaction_type: Filter by transaction type (allocation, reservation, consumption, refund, expiration, adjustment)
        - credit_source: Filter by credit source (subscription, purchased, mixed)
        - start_date: Filter by transactions after this date (YYYY-MM-DD)
        - end_date: Filter by transactions before this date (YYYY-MM-DD)
        - page: Page number (default: 1)
        - page_size: Number of results per page (default: 20, max: 100)
        """
        # Get query parameters
        transaction_type = request.query_params.get('transaction_type')
        credit_source = request.query_params.get('credit_source')
        start_date = request.query_params.get('start_date')
        end_date = request.query_params.get('end_date')
        
        # Start with all transactions for the user
        transactions = CreditTransaction.objects.filter(user=request.user)
        
        # Apply filters if provided
        if transaction_type:
            transactions = transactions.filter(transaction_type=transaction_type)
        
        if credit_source:
            transactions = transactions.filter(credit_source=credit_source)
        
        if start_date:
            transactions = transactions.filter(created_at__gte=start_date)
        
        if end_date:
            transactions = transactions.filter(created_at__lte=end_date)
        
        # Order by most recent first
        transactions = transactions.order_by('-created_at')
        
        # Apply pagination
        paginator = self.pagination_class()
        paginated_transactions = paginator.paginate_queryset(transactions, request)
        
        # Serialize the data
        serializer = CreditTransactionSerializer(paginated_transactions, many=True)
        
        # Return paginated response
        return paginator.get_paginated_response(serializer.data)


class CreditStatsView(APIView):
    """
    API endpoint for retrieving a user's credit usage statistics.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request, format=None):
        """
        Get the current user's credit usage statistics.
        
        This endpoint provides aggregate statistics on credit usage for the current user,
        including credits received, credits used, and current balance.
        
        Query Parameters:
        - period_days: Number of days to analyze (default: 30)
        
        Returns:
        - period: Start and end dates for the analysis period
        - credits_received: Credits received during the period (subscription, purchased, total)
        - credits_used: Credits used during the period (total, breakdown by analysis type)
        - current_balance: Current credit balance (subscription, purchased, total)
        """
        # Get query parameters
        period_days = request.query_params.get('period_days', 30)
        try:
            period_days = int(period_days)
        except (ValueError, TypeError):
            period_days = 30
        
        period_end = timezone.now()
        period_start = period_end - timezone.timedelta(days=period_days)
        
        # Get credit usage stats
        stats = get_credit_usage_stats(
            user=request.user,
            period_start=period_start,
            period_end=period_end
        )
        
        # Serialize the data
        serializer = CreditStatsSerializer(stats)
        
        return Response(serializer.data)


class CreditPackageView(APIView):
    """
    API endpoint for retrieving available credit packages.
    """
    permission_classes = [permissions.IsAuthenticated, IsPremiumUser]
    
    def get(self, request, format=None):
        """
        Get available credit packages.
        
        This endpoint provides information about available credit packages that
        premium users can purchase. Each package includes:
        - id: Unique identifier for the package
        - name: Display name for the package
        - credits: Number of credits in the package
        - price: Cost of the package in USD
        
        Note: This endpoint is only accessible to premium users.
        """
        packages = CreditPackageSerializer.get_credit_packages()
        serializer = CreditPackageSerializer(packages, many=True)
        return Response(serializer.data)


class CreditPurchaseView(APIView):
    """
    API endpoint for purchasing credit packages.
    """
    permission_classes = [permissions.IsAuthenticated, IsPremiumUser]
    throttle_classes = [CreditPurchaseRateThrottle]
    
    def post(self, request, format=None):
        """
        Purchase a credit package.
        
        This endpoint initiates a purchase process for a credit package.
        It validates the package ID and returns a checkout URL for the payment.
        
        Request Body:
        - package_id: ID of the credit package to purchase (small, medium, large)
        
        Returns:
        - message: Status message
        - package: Details of the package being purchased
        - checkout_url: URL to redirect the user to for payment
        
        Note: This is a placeholder implementation. The actual payment integration
        will be implemented in Task #21 (One-time Payments).
        
        Only premium users can purchase additional credits.
        """
        serializer = CreditPurchaseSerializer(data=request.data)
        
        if serializer.is_valid():
            package_id = serializer.validated_data['package_id']
            
            # Get package details
            packages = CreditPackageSerializer.get_credit_packages()
            package = next((p for p in packages if p['id'] == package_id), None)
            
            if not package:
                return Response(
                    {"error": f"Package with ID '{package_id}' not found"},
                    status=status.HTTP_404_NOT_FOUND
                )
            
            # Placeholder for actual payment integration
            # This will be replaced with Stripe integration in Task #21
            return Response({
                "message": "Credit package purchase initiated",
                "package": package,
                "next_steps": "The actual payment integration will be implemented in Task #21 (One-time Payments)",
                "checkout_url": "/api/v1/payments/checkout/?package_id=" + package_id
            })
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class ActiveReservationsView(APIView):
    """
    API endpoint for retrieving a user's active credit reservations.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request, format=None):
        """
        Get the current user's active credit reservations.
        
        This endpoint returns all pending credit reservations for the current user.
        These are credits that have been reserved for an operation but not yet
        consumed or refunded.
        
        Returns a list of reservations, each including:
        - id: Unique identifier for the reservation
        - analysis_type: Type of analysis the credits are reserved for
        - analysis_id: ID of the analysis (if available)
        - subscription_credits: Number of subscription credits reserved
        - purchased_credits: Number of purchased credits reserved
        - total_credits: Total credits reserved
        - status: Status of the reservation (always 'pending' for this endpoint)
        - created_at: When the reservation was created
        - expires_at: When the reservation will expire if not consumed
        - is_expired: Whether the reservation has expired
        """
        # Get only pending reservations
        reservations = CreditReservation.objects.filter(
            user=request.user,
            status='pending'
        ).order_by('-created_at')
        
        serializer = CreditReservationSerializer(reservations, many=True)
        return Response(serializer.data)