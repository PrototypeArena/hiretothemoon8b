"""
Services module for subscription-related business logic.
This module contains functions that implement the core business rules
for subscriptions, credits, and payments.
"""

from django.utils import timezone
from django.db import transaction
from django.conf import settings
from .models import (
    SubscriptionPlan, UserSubscription, 
    SubscriptionHistory, CreditPackage, CreditPurchase
)
# Import the functions from the services package to maintain backward compatibility
from .services.subscription_management import change_subscription_plan, cancel_subscription, reactivate_subscription


def get_subscription_plan_by_type(plan_type):
    """
    Get the active subscription plan of the specified type.
    
    Args:
        plan_type (str): The type of plan ('Candidate', 'Employer', or 'Premium')
        
    Returns:
        SubscriptionPlan: The active subscription plan of the specified type
        
    Raises:
        SubscriptionPlan.DoesNotExist: If no active plan of that type exists
    """
    return SubscriptionPlan.objects.get(
        plan_type=plan_type,
        is_active=True
    )


def get_all_active_plans():
    """
    Get all active subscription plans.
    
    Returns:
        QuerySet: All active subscription plans, ordered by price
    """
    return SubscriptionPlan.objects.filter(
        is_active=True
    ).order_by('price')


def get_all_active_credit_packages():
    """
    Get all active credit packages.
    
    Returns:
        QuerySet: All active credit packages, ordered by credits
    """
    return CreditPackage.objects.filter(
        is_active=True
    ).order_by('credits')


def get_user_subscription(user):
    """
    Get the user's current subscription if it exists.
    
    Args:
        user: The user to get the subscription for
        
    Returns:
        UserSubscription or None: The user's subscription or None if it doesn't exist
    """
    try:
        return UserSubscription.objects.get(user=user)
    except UserSubscription.DoesNotExist:
        return None


@transaction.atomic
def create_subscription(user, plan, stripe_subscription_id=None, stripe_customer_id=None):
    """
    Create a new subscription for the user.
    
    Args:
        user: The user to create the subscription for
        plan: The subscription plan to subscribe to
        stripe_subscription_id (str, optional): The Stripe subscription ID
        stripe_customer_id (str, optional): The Stripe customer ID
        
    Returns:
        UserSubscription: The newly created subscription
        
    Raises:
        ValueError: If the user already has a subscription
    """
    # Check if user already has a subscription
    if UserSubscription.objects.filter(user=user).exists():
        raise ValueError(f"User {user.email} already has a subscription")
    
    # Calculate the end of the current period (1 month from now)
    current_period_end = timezone.now() + timezone.timedelta(days=30)
    
    # Create the subscription
    subscription = UserSubscription.objects.create(
        user=user,
        plan=plan,
        status='Active',
        current_period_credits=plan.monthly_credits,
        current_period_credits_used=0,
        purchased_credits=0,
        purchased_credits_used=0,
        start_date=timezone.now(),
        current_period_start=timezone.now(),
        current_period_end=current_period_end,
        stripe_subscription_id=stripe_subscription_id,
        stripe_customer_id=stripe_customer_id
    )
    
    # Update the user's profile type to match the subscription plan type
    if user.profile.profile_type != plan.plan_type:
        user.profile.profile_type = plan.plan_type
        user.profile.save()
    
    # Update the user's subscription status
    user.subscription_status = 'Active'
    user.save()
    
    return subscription


@transaction.atomic
def reset_monthly_credits(subscription):
    """
    Reset the user's monthly credits on subscription renewal.
    
    Args:
        subscription: The subscription to reset credits for
        
    Returns:
        UserSubscription: The updated subscription
    """
    # Update the subscription period
    subscription.current_period_start = timezone.now()
    subscription.current_period_end = timezone.now() + timezone.timedelta(days=30)
    
    # Reset credits
    old_credits = subscription.current_period_credits
    subscription.current_period_credits = subscription.plan.monthly_credits
    subscription.current_period_credits_used = 0
    
    subscription.save()
    
    # Create a history record
    SubscriptionHistory.objects.create(
        user=subscription.user,
        subscription=subscription,
        action='credits_reset',
        credits_affected=subscription.current_period_credits - old_credits,
        details={
            'old_credits': old_credits,
            'new_credits': subscription.current_period_credits,
            'renewal_date': timezone.now().isoformat()
        }
    )
    
    return subscription


@transaction.atomic
def reserve_credits(subscription, credits_needed):
    """
    Reserve credits for an analysis operation.
    
    Args:
        subscription: The subscription to reserve credits from
        credits_needed: The number of credits to reserve
        
    Returns:
        bool: True if credits were successfully reserved, False otherwise
        
    Raises:
        ValueError: If the subscription is not active or the user doesn't have enough credits
    """
    if not subscription.is_active:
        raise ValueError("Cannot reserve credits for an inactive subscription")
    
    # Check if the user has enough credits
    available_credits = subscription.total_available_credits
    if available_credits < credits_needed:
        raise ValueError(f"Insufficient credits. Needed: {credits_needed}, Available: {available_credits}")
    
    # Determine how to allocate the credits between subscription and purchased credits
    subscription_credits_to_use = min(
        subscription.available_subscription_credits, 
        credits_needed
    )
    purchased_credits_to_use = credits_needed - subscription_credits_to_use
    
    # Update the subscription
    subscription.current_period_credits_used += subscription_credits_to_use
    subscription.purchased_credits_used += purchased_credits_to_use
    subscription.save()
    
    # Create a history record
    SubscriptionHistory.objects.create(
        user=subscription.user,
        subscription=subscription,
        action='credits_used',
        credits_affected=-credits_needed,
        details={
            'subscription_credits_used': subscription_credits_to_use,
            'purchased_credits_used': purchased_credits_to_use,
            'total_credits_used': credits_needed,
            'operation': 'reserve',
            'timestamp': timezone.now().isoformat()
        }
    )
    
    return True


@transaction.atomic
def refund_credits(subscription, credits_to_refund, subscription_credits_used=None, purchased_credits_used=None):
    """
    Refund credits that were reserved but not used.
    
    Args:
        subscription: The subscription to refund credits to
        credits_to_refund: The total number of credits to refund
        subscription_credits_used: The number of subscription credits that were used
        purchased_credits_used: The number of purchased credits that were used
        
    Returns:
        UserSubscription: The updated subscription
    """
    # If specific allocation not provided, assume proportional refund
    if subscription_credits_used is None or purchased_credits_used is None:
        # Calculate the proportion of each type used
        total_used = subscription.current_period_credits_used + subscription.purchased_credits_used
        if total_used == 0:
            # If no credits used, refund everything to subscription credits
            subscription_credits_to_refund = credits_to_refund
            purchased_credits_to_refund = 0
        else:
            # Otherwise, refund proportionally
            subscription_proportion = subscription.current_period_credits_used / total_used
            subscription_credits_to_refund = min(
                int(credits_to_refund * subscription_proportion),
                subscription.current_period_credits_used
            )
            purchased_credits_to_refund = credits_to_refund - subscription_credits_to_refund
    else:
        # Use the specified allocation
        subscription_credits_to_refund = min(subscription_credits_used, subscription.current_period_credits_used)
        purchased_credits_to_refund = min(purchased_credits_used, subscription.purchased_credits_used)
    
    # Update the subscription
    subscription.current_period_credits_used -= subscription_credits_to_refund
    subscription.purchased_credits_used -= purchased_credits_to_refund
    subscription.save()
    
    # Create a history record
    SubscriptionHistory.objects.create(
        user=subscription.user,
        subscription=subscription,
        action='credits_refunded',
        credits_affected=credits_to_refund,
        details={
            'subscription_credits_refunded': subscription_credits_to_refund,
            'purchased_credits_refunded': purchased_credits_to_refund,
            'total_credits_refunded': credits_to_refund,
            'timestamp': timezone.now().isoformat()
        }
    )
    
    return subscription


@transaction.atomic
def create_credit_purchase(user, package):
    """
    Create a new credit purchase record.
    
    Args:
        user: The user purchasing credits
        package: The credit package being purchased
        
    Returns:
        CreditPurchase: The newly created purchase record
        
    Raises:
        ValueError: If the user doesn't have a subscription or isn't allowed to purchase credits
    """
    # Get the user's subscription
    try:
        subscription = UserSubscription.objects.get(user=user)
    except UserSubscription.DoesNotExist:
        raise ValueError("User does not have an active subscription")
    
    # Check if the user is allowed to purchase credits
    if not subscription.plan.can_purchase_additional_credits:
        raise ValueError(f"The {subscription.plan.name} does not allow purchasing additional credits")
    
    # Create the purchase record
    purchase = CreditPurchase.objects.create(
        user=user,
        package=package,
        credits=package.credits,
        amount_paid=package.price,
        currency=package.currency,
        status='pending',
        purchased_at=timezone.now()
    )
    
    return purchase


@transaction.atomic
def complete_credit_purchase(purchase):
    """
    Complete a credit purchase and add the credits to the user's subscription.
    
    Args:
        purchase: The purchase to complete
        
    Returns:
        CreditPurchase: The updated purchase record
        
    Raises:
        ValueError: If the purchase is not in pending status
    """
    if purchase.status != 'pending':
        raise ValueError(f"Cannot complete purchase in {purchase.status} status")
    
    # Update the purchase
    purchase.status = 'completed'
    purchase.completed_at = timezone.now()
    purchase.save()
    
    # Add credits to the user's subscription
    try:
        subscription = UserSubscription.objects.get(user=purchase.user)
        subscription.purchased_credits += purchase.credits
        subscription.save()
        
        # Create a history record
        SubscriptionHistory.objects.create(
            user=purchase.user,
            subscription=subscription,
            action='credits_added',
            credits_affected=purchase.credits,
            details={
                'purchase_id': str(purchase.id),
                'package_id': str(purchase.package.id),
                'package_name': purchase.package.name,
                'credits_added': purchase.credits,
                'amount_paid': str(purchase.amount_paid),
                'timestamp': timezone.now().isoformat()
            }
        )
    except UserSubscription.DoesNotExist:
        # This shouldn't happen since we check for a subscription when creating the purchase,
        # but just in case, mark the purchase as failed
        purchase.status = 'failed'
        purchase.save()
        raise ValueError("User does not have an active subscription")
    
    return purchase