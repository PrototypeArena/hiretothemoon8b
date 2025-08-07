"""
API compatibility layer for legacy frontend clients.
This module provides adapters for the new credit system to support
legacy frontend clients that expect different response formats.
"""

from rest_framework import serializers
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.utils.decorators import method_decorator
from django.views.decorators.cache import cache_page

from .models import CreditBalance


class LegacyCreditBalanceSerializer(serializers.ModelSerializer):
    """
    Legacy serializer for credit balance compatibility with frontend.
    Simplifies the complex credit balance model to match the legacy frontend expectation.
    """
    balance = serializers.SerializerMethodField()
    user_id = serializers.SerializerMethodField()
    updated_at = serializers.SerializerMethodField()
    
    class Meta:
        model = CreditBalance
        fields = ['id', 'user_id', 'balance', 'updated_at']
    
    def get_balance(self, obj):
        """
        Return total available credits as 'balance' field for backward compatibility.
        """
        return obj.total_available_credits
        
    def get_user_id(self, obj):
        """
        Get the user ID from the related user object.
        """
        return obj.user.id if obj.user else None
        
    def get_updated_at(self, obj):
        """
        Map last_updated to updated_at for compatibility.
        """
        return obj.last_updated.isoformat() if obj.last_updated else None
    
    def to_representation(self, instance):
        """
        Override representation to ensure it works even with partial data.
        """
        data = super().to_representation(instance)
        
        # Convert UUID to string if needed
        if 'id' in data and data['id'] and not isinstance(data['id'], str):
            data['id'] = str(data['id'])
            
        # Use user ID for user_id field
        if hasattr(instance, 'user') and instance.user and hasattr(instance.user, 'id'):
            data['user_id'] = instance.user.id
            
        # Make sure updated_at is in the right format
        if 'updated_at' in data and not data['updated_at']:
            data['updated_at'] = instance.last_updated.isoformat() if hasattr(instance, 'last_updated') else None
            
        return data


class LegacyCreditBalanceView(APIView):
    """
    API endpoint for retrieving a user's credit balance in legacy format.
    This provides compatibility with frontend clients expecting the old format.
    """
    permission_classes = [IsAuthenticated]
    
    # Remove cache to ensure fresh balance is always shown
    def get(self, request, format=None):
        """
        Get the current user's credit balance in legacy format.
        Returns a simplified credit balance object with a single 'balance' field
        representing total available credits.
        """
        try:
            credit_balance = CreditBalance.objects.get(user=request.user)
            # Force the total available credits calculation
            total_credits = credit_balance.subscription_credits_total - credit_balance.subscription_credits_used
            
            # Create a simplified balance object
            serializer = LegacyCreditBalanceSerializer(credit_balance)
            
            # Additional debugging
            print(f"DEBUG: User {request.user.id} ({request.user.email}) credit balance:")
            print(f"  - Subscription total: {credit_balance.subscription_credits_total}")
            print(f"  - Subscription used: {credit_balance.subscription_credits_used}")
            print(f"  - Available subscription: {credit_balance.available_subscription_credits}")
            print(f"  - Total available: {credit_balance.total_available_credits}")
            print(f"  - Returning balance: {total_credits}")
            
            return Response(serializer.data)
        except CreditBalance.DoesNotExist:
            # Return empty balance if not found
            print(f"DEBUG: No credit balance found for user {request.user.id} ({request.user.email})")
            return Response({
                'id': None,
                'user_id': request.user.id,
                'balance': 0,
                'updated_at': None
            })