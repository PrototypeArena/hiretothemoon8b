"""
Stripe webhook handlers for payment events.

This module contains handlers for various Stripe webhook events, such as:
- checkout.session.completed
- invoice.paid
- invoice.payment_failed
- customer.subscription.updated
- customer.subscription.deleted

Each handler is responsible for processing a specific event type and
updating the database accordingly.
"""

import logging
import stripe
from django.utils import timezone
from django.conf import settings
from django.db import transaction
from django.contrib.auth import get_user_model

from audit.models import AuthAuditLog
from .models import (
    SubscriptionPlan, UserSubscription, CreditPackage, CreditPurchase
)
from .services import (
    create_subscription, change_subscription_plan, cancel_subscription
)
from .services.stripe_service import StripeSubscriptionService, StripePaymentService
from credits.services import CreditService

# Create logger
logger = logging.getLogger('subscriptions.webhooks')

# Get user model
User = get_user_model()

# Dictionary to track processed events
processed_events = {}


def handle_checkout_session_completed(event, request=None):
    """
    Handle a checkout.session.completed event.
    
    This event is triggered when a customer completes the Stripe checkout process,
    either for a new subscription or a one-time payment.
    
    Args:
        event: The Stripe event
        request: Optional HTTP request object for audit logging
        
    Returns:
        dict: Response data
    """
    checkout_session = event['data']['object']
    mode = checkout_session.get('mode')
    
    if mode == 'subscription':
        return _handle_subscription_checkout(event, checkout_session, request)
    elif mode == 'payment':
        return _handle_payment_checkout(event, checkout_session, request)
    else:
        logger.warning(f"Unhandled checkout session mode: {mode}")
        return {'status': 'unhandled', 'message': f'Unhandled checkout mode: {mode}'}


def _handle_subscription_checkout(event, checkout_session, request=None):
    """
    Handle a completed subscription checkout.
    
    Args:
        event: The Stripe event
        checkout_session: The checkout session data
        request: Optional HTTP request object for audit logging
        
    Returns:
        dict: Response data
    """
    try:
        session_id = checkout_session['id']
        
        # Process subscription data
        subscription_data = StripeSubscriptionService.handle_checkout_session_completed(session_id)
        
        # Get user and plan
        user = User.objects.get(id=subscription_data['user_id'])
        plan = SubscriptionPlan.objects.get(plan_type=subscription_data['plan_type'], is_active=True)
        
        # Create the subscription
        with transaction.atomic():
            subscription = create_subscription(
                user, 
                plan, 
                stripe_subscription_id=subscription_data.get('stripe_subscription_id'),
                stripe_customer_id=subscription_data.get('stripe_customer_id')
            )
        
        # Log the subscription creation
        if request:
            AuthAuditLog.objects.create(
                user=user,
                action='SUBSCRIPTION_CREATED_WEBHOOK',
                ip_address=request.META.get('REMOTE_ADDR', None),
                user_agent=request.META.get('HTTP_USER_AGENT', None),
                status='SUCCESS',
                details={
                    'plan_id': str(plan.id),
                    'plan_name': plan.name,
                    'plan_type': plan.plan_type,
                    'event_id': event['id'],
                    'stripe_subscription_id': subscription_data.get('stripe_subscription_id')
                }
            )
        
        logger.info(f"Created subscription for user {user.id}, plan {plan.plan_type}")
        
        return {
            'status': 'success',
            'message': f'Subscription created for user {user.id}',
            'subscription_id': str(subscription.id)
        }
    
    except User.DoesNotExist:
        logger.error(f"User not found for checkout session {checkout_session['id']}")
        return {'status': 'error', 'message': 'User not found'}
    
    except SubscriptionPlan.DoesNotExist:
        logger.error(f"Subscription plan not found for type {subscription_data.get('plan_type')}")
        return {'status': 'error', 'message': 'Subscription plan not found'}
    
    except Exception as e:
        logger.error(f"Error processing subscription checkout: {str(e)}")
        return {'status': 'error', 'message': str(e)}


def _handle_payment_checkout(event, checkout_session, request=None):
    """
    Handle a completed one-time payment checkout.
    
    Args:
        event: The Stripe event
        checkout_session: The checkout session data
        request: Optional HTTP request object for audit logging
        
    Returns:
        dict: Response data
    """
    try:
        session_id = checkout_session['id']
        metadata = checkout_session.get('metadata', {})
        
        # Extract user_id and package_id from metadata
        user_id = metadata.get('user_id') or checkout_session.get('client_reference_id')
        package_id = metadata.get('package_id')
        
        if not user_id or not package_id:
            logger.error(f"Missing user_id or package_id in checkout session {session_id}")
            return {'status': 'error', 'message': 'Missing metadata'}
        
        # Process the payment using the payment service
        payment_data = StripePaymentService.handle_checkout_session_completed(session_id)
        
        # Get the user and purchase record
        user = User.objects.get(id=user_id)
        
        # Find the purchase record
        purchase = CreditPurchase.objects.get(
            user=user,
            package_id=package_id,
            status='pending'
        )
        
        # Update the purchase with payment data
        with transaction.atomic():
            purchase.payment_intent_id = payment_data.get('payment_intent_id')
            purchase.payment_method = payment_data.get('payment_method')
            purchase.receipt_url = payment_data.get('receipt_url')
            purchase.status = 'completed'
            purchase.completed_at = timezone.now()
            purchase.save()
            
            # Allocate the credits to the user's balance
            CreditService.allocate_purchased_credits(
                user=user,
                amount=purchase.credits,
                purchase=purchase,
                description=f"Purchase of {purchase.credits} credits for ${purchase.amount_paid} {purchase.currency}"
            )
            
            # Update the user's subscription with the purchased credits
            try:
                subscription = UserSubscription.objects.get(user=user)
                subscription.purchased_credits += purchase.credits
                subscription.save()
            except UserSubscription.DoesNotExist:
                logger.warning(f"User {user_id} has no subscription when completing credit purchase")
        
        # Log the successful purchase
        if request:
            AuthAuditLog.objects.create(
                user=user,
                action='CREDIT_PURCHASE_COMPLETED_WEBHOOK',
                ip_address=request.META.get('REMOTE_ADDR', None),
                user_agent=request.META.get('HTTP_USER_AGENT', None),
                status='SUCCESS',
                details={
                    'purchase_id': str(purchase.id),
                    'package_id': str(purchase.package.id),
                    'credits': purchase.credits,
                    'event_id': event['id'],
                    'session_id': session_id
                }
            )
        
        logger.info(f"Completed credit purchase for user {user.id}, credits {purchase.credits}")
        
        return {
            'status': 'success',
            'message': f'Credit purchase completed for user {user.id}',
            'purchase_id': str(purchase.id)
        }
        
    except User.DoesNotExist:
        logger.error(f"User with ID {user_id} not found for checkout session {session_id}")
        return {'status': 'error', 'message': 'User not found'}
    
    except CreditPurchase.DoesNotExist:
        logger.error(f"Pending purchase not found for user {user_id}, package {package_id}")
        return {'status': 'error', 'message': 'Purchase not found'}
    
    except Exception as e:
        logger.error(f"Error processing credit purchase: {str(e)}")
        return {'status': 'error', 'message': str(e)}


def handle_invoice_paid(event, request=None):
    """
    Handle an invoice.paid event.
    
    This event is triggered when an invoice is paid, typically for subscription renewals.
    We need to reset the subscription credits when this happens.
    
    Args:
        event: The Stripe event
        request: Optional HTTP request object for audit logging
        
    Returns:
        dict: Response data
    """
    try:
        invoice = event['data']['object']
        subscription_id = invoice.get('subscription')
        
        if not subscription_id:
            logger.warning(f"Invoice {invoice['id']} has no subscription ID")
            return {'status': 'unhandled', 'message': 'Invoice has no subscription ID'}
        
        # Find the subscription in our database
        try:
            subscription = UserSubscription.objects.get(stripe_subscription_id=subscription_id)
        except UserSubscription.DoesNotExist:
            logger.error(f"Subscription {subscription_id} not found in database")
            return {'status': 'error', 'message': 'Subscription not found'}
        
        # Get the user
        user = subscription.user
        
        # Reset the subscription credits
        with transaction.atomic():
            # Update subscription period details
            subscription.current_period_start = timezone.now()
            subscription.current_period_end = timezone.datetime.fromtimestamp(invoice['period_end'])
            
            # Reset the credits
            subscription.current_period_credits = subscription.plan.monthly_credits
            subscription.current_period_credits_used = 0
            subscription.save()
            
            # Update credit balance
            CreditService.reset_monthly_subscription_credits(subscription)
        
        # Log the subscription renewal
        if request:
            AuthAuditLog.objects.create(
                user=user,
                action='SUBSCRIPTION_RENEWED_WEBHOOK',
                ip_address=request.META.get('REMOTE_ADDR', None),
                user_agent=request.META.get('HTTP_USER_AGENT', None),
                status='SUCCESS',
                details={
                    'event_id': event['id'],
                    'invoice_id': invoice['id'],
                    'subscription_id': subscription_id,
                    'plan_id': str(subscription.plan.id),
                    'plan_name': subscription.plan.name,
                    'plan_type': subscription.plan.plan_type,
                    'credits_reset': subscription.plan.monthly_credits
                }
            )
        
        logger.info(f"Reset credits for subscription {subscription_id}, user {user.id}")
        
        return {
            'status': 'success',
            'message': f'Credits reset for subscription {subscription_id}',
            'subscription_id': str(subscription.id)
        }
        
    except Exception as e:
        logger.error(f"Error processing invoice.paid event: {str(e)}")
        return {'status': 'error', 'message': str(e)}


def handle_invoice_payment_failed(event, request=None):
    """
    Handle an invoice.payment_failed event.
    
    This event is triggered when an invoice payment fails, typically for subscription renewals.
    We need to update the subscription status when this happens.
    
    Args:
        event: The Stripe event
        request: Optional HTTP request object for audit logging
        
    Returns:
        dict: Response data
    """
    try:
        invoice = event['data']['object']
        subscription_id = invoice.get('subscription')
        
        if not subscription_id:
            logger.warning(f"Invoice {invoice['id']} has no subscription ID")
            return {'status': 'unhandled', 'message': 'Invoice has no subscription ID'}
        
        # Find the subscription in our database
        try:
            subscription = UserSubscription.objects.get(stripe_subscription_id=subscription_id)
        except UserSubscription.DoesNotExist:
            logger.error(f"Subscription {subscription_id} not found in database")
            return {'status': 'error', 'message': 'Subscription not found'}
        
        # Get the user
        user = subscription.user
        
        # Update the subscription status
        with transaction.atomic():
            # Update status to Past Due
            old_status = subscription.status
            subscription.status = 'Past Due'
            subscription.save()
            
            # Update the user's subscription status if needed
            if hasattr(user, 'subscription_status'):
                user.subscription_status = 'Past Due'
                user.save(update_fields=['subscription_status'])
            
            # Create subscription history entry
            from .models import SubscriptionHistory
            SubscriptionHistory.objects.create(
                user=user,
                subscription=subscription,
                action='payment_failed',
                from_status=old_status,
                to_status='Past Due',
                details={
                    'event_id': event['id'],
                    'invoice_id': invoice['id'],
                    'stripe_subscription_id': subscription_id,
                    'attempt_count': invoice.get('attempt_count', 1),
                    'next_payment_attempt': invoice.get('next_payment_attempt')
                }
            )
        
        # Log the payment failure
        if request:
            AuthAuditLog.objects.create(
                user=user,
                action='SUBSCRIPTION_PAYMENT_FAILED_WEBHOOK',
                ip_address=request.META.get('REMOTE_ADDR', None),
                user_agent=request.META.get('HTTP_USER_AGENT', None),
                status='SUCCESS',
                details={
                    'event_id': event['id'],
                    'invoice_id': invoice['id'],
                    'subscription_id': subscription_id,
                    'plan_id': str(subscription.plan.id),
                    'plan_name': subscription.plan.name,
                    'old_status': old_status,
                    'new_status': 'Past Due',
                    'attempt_count': invoice.get('attempt_count', 1),
                    'next_payment_attempt': invoice.get('next_payment_attempt')
                }
            )
        
        logger.info(f"Updated subscription status to Past Due for {subscription_id}, user {user.id}")
        
        return {
            'status': 'success',
            'message': f'Subscription status updated to Past Due for {subscription_id}',
            'subscription_id': str(subscription.id)
        }
        
    except Exception as e:
        logger.error(f"Error processing invoice.payment_failed event: {str(e)}")
        return {'status': 'error', 'message': str(e)}


def handle_customer_subscription_updated(event, request=None):
    """
    Handle a customer.subscription.updated event.
    
    This event is triggered when a subscription is updated, such as when a plan changes
    or when the status changes.
    
    Args:
        event: The Stripe event
        request: Optional HTTP request object for audit logging
        
    Returns:
        dict: Response data
    """
    try:
        # Get the subscription data from the event
        stripe_subscription = event['data']['object']
        subscription_id = stripe_subscription['id']
        
        # Process the subscription using the subscription service
        subscription_data = StripeSubscriptionService.handle_subscription_updated(subscription_id)
        
        # Get the user
        user = User.objects.get(id=subscription_data['user_id'])
        
        # Find the subscription in our database
        try:
            subscription = UserSubscription.objects.get(user=user)
            
            # Track changes for logging
            changes = {}
            
            # Check if the subscription status changed
            if subscription.status != subscription_data['status']:
                old_status = subscription.status
                new_status = subscription_data['status']
                changes['status'] = {'old': old_status, 'new': new_status}
                
                # Update the subscription status
                subscription.status = new_status
                
                # If the subscription was canceled, set the canceled_at timestamp
                if new_status == 'Canceled' and subscription_data.get('canceled_at'):
                    subscription.canceled_at = timezone.datetime.fromtimestamp(subscription_data['canceled_at'])
                
                # Update the user's subscription status if needed
                if hasattr(user, 'subscription_status'):
                    user.subscription_status = new_status
                    user.save(update_fields=['subscription_status'])
                
                # Create subscription history entry for status change
                from .models import SubscriptionHistory
                SubscriptionHistory.objects.create(
                    user=user,
                    subscription=subscription,
                    action='status_changed',
                    from_status=old_status,
                    to_status=new_status,
                    details={
                        'event_id': event['id'],
                        'stripe_subscription_id': subscription_id
                    }
                )
            
            # Check if the plan type changed
            current_plan_type = subscription.plan.plan_type
            new_plan_type = subscription_data['plan_type']
            
            if current_plan_type != new_plan_type:
                changes['plan'] = {'old': current_plan_type, 'new': new_plan_type}
                
                # Get the new plan
                try:
                    new_plan = SubscriptionPlan.objects.get(plan_type=new_plan_type, is_active=True)
                    
                    # Change the subscription plan
                    change_subscription_plan(subscription, new_plan)
                except SubscriptionPlan.DoesNotExist:
                    logger.error(f"Plan {new_plan_type} not found for subscription update {subscription_id}")
                    return {'status': 'error', 'message': 'Plan not found'}
            
            # Save the subscription if there were changes
            if changes:
                subscription.save()
            
            # Log the subscription update
            if request and changes:
                AuthAuditLog.objects.create(
                    user=user,
                    action='SUBSCRIPTION_UPDATED_WEBHOOK',
                    ip_address=request.META.get('REMOTE_ADDR', None),
                    user_agent=request.META.get('HTTP_USER_AGENT', None),
                    status='SUCCESS',
                    details={
                        'event_id': event['id'],
                        'subscription_id': subscription_id,
                        'changes': changes
                    }
                )
            
            logger.info(f"Updated subscription {subscription_id} for user {user.id}: {changes}")
            
            return {
                'status': 'success',
                'message': f'Subscription updated for user {user.id}',
                'subscription_id': str(subscription.id),
                'changes': changes
            }
            
        except UserSubscription.DoesNotExist:
            # This shouldn't happen, but log it just in case
            logger.error(f"Subscription not found for user {user.id} during update of {subscription_id}")
            return {'status': 'error', 'message': 'Subscription not found'}
            
    except User.DoesNotExist:
        logger.error(f"User not found for subscription update {subscription_id}")
        return {'status': 'error', 'message': 'User not found'}
        
    except Exception as e:
        logger.error(f"Error processing subscription.updated event: {str(e)}")
        return {'status': 'error', 'message': str(e)}


def handle_customer_subscription_deleted(event, request=None):
    """
    Handle a customer.subscription.deleted event.
    
    This event is triggered when a subscription is deleted in Stripe.
    
    Args:
        event: The Stripe event
        request: Optional HTTP request object for audit logging
        
    Returns:
        dict: Response data
    """
    try:
        # Get the subscription data from the event
        stripe_subscription = event['data']['object']
        subscription_id = stripe_subscription['id']
        
        # Process the subscription using the subscription service
        subscription_data = StripeSubscriptionService.handle_subscription_updated(subscription_id)
        
        # Get the user
        user = User.objects.get(id=subscription_data['user_id'])
        
        # Find the subscription in our database
        try:
            subscription = UserSubscription.objects.get(user=user)
            
            # Cancel the subscription
            cancel_subscription(subscription)
            
            # Log the cancellation
            if request:
                AuthAuditLog.objects.create(
                    user=user,
                    action='SUBSCRIPTION_CANCELED_WEBHOOK',
                    ip_address=request.META.get('REMOTE_ADDR', None),
                    user_agent=request.META.get('HTTP_USER_AGENT', None),
                    status='SUCCESS',
                    details={
                        'event_id': event['id'],
                        'subscription_id': subscription_id,
                        'plan_id': str(subscription.plan.id),
                        'plan_name': subscription.plan.name,
                        'stripe_subscription_id': subscription_id
                    }
                )
            
            logger.info(f"Canceled subscription {subscription_id} for user {user.id}")
            
            return {
                'status': 'success',
                'message': f'Subscription canceled for user {user.id}',
                'subscription_id': str(subscription.id)
            }
            
        except UserSubscription.DoesNotExist:
            # This shouldn't happen, but log it just in case
            logger.error(f"Subscription not found for user {user.id} during deletion of {subscription_id}")
            return {'status': 'error', 'message': 'Subscription not found'}
            
    except User.DoesNotExist:
        logger.error(f"User not found for subscription deletion {subscription_id}")
        return {'status': 'error', 'message': 'User not found'}
        
    except Exception as e:
        logger.error(f"Error processing subscription.deleted event: {str(e)}")
        return {'status': 'error', 'message': str(e)}


def mark_event_processed(event_id):
    """
    Mark an event as processed to prevent duplicate processing.
    
    Args:
        event_id: The Stripe event ID
    """
    processed_events[event_id] = {
        'processed_at': timezone.now(),
        'status': 'processed'
    }


def is_event_processed(event_id):
    """
    Check if an event has already been processed.
    
    Args:
        event_id: The Stripe event ID
        
    Returns:
        bool: True if the event has been processed, False otherwise
    """
    return event_id in processed_events


def get_event_handler(event_type):
    """
    Get the appropriate handler function for a given event type.
    
    Args:
        event_type: The Stripe event type
        
    Returns:
        function: The handler function or None if not supported
    """
    handlers = {
        'checkout.session.completed': handle_checkout_session_completed,
        'invoice.paid': handle_invoice_paid,
        'invoice.payment_failed': handle_invoice_payment_failed,
        'customer.subscription.updated': handle_customer_subscription_updated,
        'customer.subscription.deleted': handle_customer_subscription_deleted
    }
    
    return handlers.get(event_type)


# Development utilities for testing

def simulate_event(event_type, object_id=None, user=None):
    """
    Simulate a Stripe webhook event for testing.
    Only available in development mode.
    
    Args:
        event_type: The Stripe event type to simulate
        object_id: The ID of the object (session, subscription, invoice, etc.)
        user: The user to associate with the event
        
    Returns:
        dict: The simulated event data
        
    Raises:
        ValueError: If not in development mode
    """
    if not settings.STRIPE_ENVIRONMENT.lower() == 'development':
        raise ValueError("Event simulation is only available in development mode")
    
    import uuid
    
    # Create a mock event
    event = {
        'id': f'evt_dev_{uuid.uuid4().hex}',
        'type': event_type,
        'created': int(timezone.now().timestamp()),
        'data': {
            'object': {}
        }
    }
    
    # Add object data based on event type
    if event_type == 'checkout.session.completed':
        event['data']['object'] = {
            'id': object_id or f'cs_dev_{uuid.uuid4().hex}',
            'mode': 'subscription',  # Default to subscription mode
            'client_reference_id': str(user.id) if user else None,
            'metadata': {
                'user_id': str(user.id) if user else None
            }
        }
    elif event_type.startswith('customer.subscription'):
        event['data']['object'] = {
            'id': object_id or f'sub_dev_{uuid.uuid4().hex}',
            'customer': user.stripe_customer_id if user and user.stripe_customer_id else f'cus_dev_{uuid.uuid4().hex}',
            'metadata': {
                'user_id': str(user.id) if user else None
            }
        }
    elif event_type.startswith('invoice'):
        event['data']['object'] = {
            'id': object_id or f'in_dev_{uuid.uuid4().hex}',
            'customer': user.stripe_customer_id if user and user.stripe_customer_id else f'cus_dev_{uuid.uuid4().hex}',
            'subscription': object_id or f'sub_dev_{uuid.uuid4().hex}'
        }
    
    return event