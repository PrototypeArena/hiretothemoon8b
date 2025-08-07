"""
Subscription management service.

This module provides functions for managing user subscriptions.
"""
import logging
from datetime import datetime, timezone

from django.conf import settings
from django.db import transaction

from ..models import UserSubscription, SubscriptionPlan, SubscriptionHistory

logger = logging.getLogger(__name__)


@transaction.atomic
def change_subscription_plan(user, new_plan_id):
    """
    Change a user's subscription plan.
    
    Args:
        user: The user whose subscription to change
        new_plan_id: ID of the new subscription plan
        
    Returns:
        Updated UserSubscription instance
        
    Raises:
        ValueError: If the new plan doesn't exist or if there's another error
    """
    try:
        # Get the new plan
        try:
            new_plan = SubscriptionPlan.objects.get(id=new_plan_id, is_active=True)
        except SubscriptionPlan.DoesNotExist:
            raise ValueError("The selected subscription plan does not exist or is not active.")
        
        # Get current subscription
        try:
            subscription = UserSubscription.objects.get(user=user, is_active=True)
        except UserSubscription.DoesNotExist:
            raise ValueError("No active subscription found.")
            
        # Store old plan for history
        old_plan = subscription.plan
        
        # Update subscription
        subscription.plan = new_plan
        subscription.updated_at = datetime.now(timezone.utc)
        subscription.save()
        
        # Create history record
        SubscriptionHistory.objects.create(
            user=user,
            action='change_plan',
            old_plan=old_plan,
            new_plan=new_plan,
            details=f"Changed subscription plan from {old_plan.name} to {new_plan.name}"
        )
        
        logger.info(f"User {user.id} changed subscription plan from {old_plan.id} to {new_plan.id}")
        
        return subscription
        
    except Exception as e:
        logger.error(f"Error changing subscription plan: {str(e)}", exc_info=True)
        raise ValueError(f"Error changing subscription plan: {str(e)}")


@transaction.atomic
def cancel_subscription(user):
    """
    Cancel a user's active subscription.
    
    Args:
        user: The user whose subscription to cancel
        
    Returns:
        Updated UserSubscription instance
        
    Raises:
        ValueError: If there's no active subscription or if there's another error
    """
    try:
        # Get current subscription
        try:
            subscription = UserSubscription.objects.get(user=user, is_active=True)
        except UserSubscription.DoesNotExist:
            raise ValueError("No active subscription found.")
            
        # Update subscription
        subscription.is_active = False
        subscription.cancelled_at = datetime.now(timezone.utc)
        subscription.updated_at = datetime.now(timezone.utc)
        subscription.save()
        
        # Create history record
        SubscriptionHistory.objects.create(
            user=user,
            action='cancel',
            old_plan=subscription.plan,
            new_plan=None,
            details=f"Cancelled subscription to {subscription.plan.name}"
        )
        
        logger.info(f"User {user.id} cancelled subscription {subscription.id}")
        
        return subscription
        
    except Exception as e:
        logger.error(f"Error cancelling subscription: {str(e)}", exc_info=True)
        raise ValueError(f"Error cancelling subscription: {str(e)}")


@transaction.atomic
def reactivate_subscription(user):
    """
    Reactivate a recently cancelled subscription.
    
    Args:
        user: The user whose subscription to reactivate
        
    Returns:
        Updated UserSubscription instance
        
    Raises:
        ValueError: If there's no cancelled subscription or if there's another error
    """
    try:
        # Get latest subscription (cancelled)
        try:
            subscription = UserSubscription.objects.filter(
                user=user, 
                is_active=False
            ).order_by('-cancelled_at').first()
            
            if not subscription:
                raise ValueError("No cancelled subscription found.")
                
            # Check if it's within the reactivation period (e.g., 30 days)
            if subscription.cancelled_at:
                days_since_cancel = (datetime.now(timezone.utc) - subscription.cancelled_at).days
                if days_since_cancel > settings.SUBSCRIPTION_REACTIVATION_WINDOW_DAYS:
                    raise ValueError(f"Subscription cannot be reactivated after {settings.SUBSCRIPTION_REACTIVATION_WINDOW_DAYS} days.")
            
        except UserSubscription.DoesNotExist:
            raise ValueError("No cancelled subscription found.")
            
        # Update subscription
        subscription.is_active = True
        subscription.cancelled_at = None
        subscription.updated_at = datetime.now(timezone.utc)
        subscription.save()
        
        # Create history record
        SubscriptionHistory.objects.create(
            user=user,
            action='reactivate',
            old_plan=None,
            new_plan=subscription.plan,
            details=f"Reactivated subscription to {subscription.plan.name}"
        )
        
        logger.info(f"User {user.id} reactivated subscription {subscription.id}")
        
        return subscription
        
    except Exception as e:
        logger.error(f"Error reactivating subscription: {str(e)}", exc_info=True)
        raise ValueError(f"Error reactivating subscription: {str(e)}")