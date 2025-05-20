"""
Stripe service for handling payment operations.

This module provides services for interacting with the Stripe API,
including customer management, subscription handling, and payment processing.
"""

import logging
import stripe
import json
from django.conf import settings
from django.urls import reverse
from django.utils import timezone
from django.core.exceptions import ObjectDoesNotExist
from django.db import transaction

# Configure Stripe API key
stripe.api_key = settings.STRIPE_SECRET_KEY

# Create logger
logger = logging.getLogger('subscriptions.stripe')

# Constants
DEVELOPMENT_MODE = settings.STRIPE_ENVIRONMENT.lower() == 'development'

class StripeCustomerService:
    """
    Service for managing Stripe customer operations.
    Handles customer creation, retrieval, and management.
    """
    
    @staticmethod
    def create_customer(user):
        """
        Create a new Stripe customer for the given user.
        
        Args:
            user: User object for whom to create a Stripe customer
            
        Returns:
            str: Stripe customer ID
            
        Raises:
            stripe.error.StripeError: If Stripe API call fails
        """
        try:
            # If user already has a Stripe customer ID, return it
            if user.stripe_customer_id:
                return user.stripe_customer_id
                
            # Create a new customer in Stripe
            customer = stripe.Customer.create(
                email=user.email,
                name=getattr(user.profile, 'full_name', None) or user.email,
                metadata={
                    'user_id': str(user.id),
                    'profile_type': getattr(user.profile, 'profile_type', None) or 'Unknown'
                }
            )
            
            # Update user with Stripe customer ID
            with transaction.atomic():
                user.stripe_customer_id = customer.id
                user.save(update_fields=['stripe_customer_id'])
                
            logger.info(f"Created Stripe customer {customer.id} for user {user.id}")
            return customer.id
            
        except stripe.error.StripeError as e:
            logger.error(f"Error creating Stripe customer for user {user.id}: {str(e)}")
            raise
    
    @staticmethod
    def get_or_create_customer(user):
        """
        Get an existing Stripe customer or create a new one.
        
        Args:
            user: User object for whom to get or create a Stripe customer
            
        Returns:
            str: Stripe customer ID
            
        Raises:
            stripe.error.StripeError: If Stripe API call fails
        """
        try:
            # If user already has a Stripe customer ID, verify it exists
            if user.stripe_customer_id:
                try:
                    # Try to retrieve the customer from Stripe
                    customer = stripe.Customer.retrieve(user.stripe_customer_id)
                    
                    # If customer is deleted in Stripe, create a new one
                    if getattr(customer, 'deleted', False):
                        return StripeCustomerService.create_customer(user)
                    
                    # Update customer email if it changed
                    if customer.email != user.email:
                        stripe.Customer.modify(
                            user.stripe_customer_id,
                            email=user.email,
                            name=getattr(user.profile, 'full_name', None) or user.email
                        )
                    
                    return user.stripe_customer_id
                    
                except stripe.error.InvalidRequestError:
                    # Customer doesn't exist in Stripe, create a new one
                    return StripeCustomerService.create_customer(user)
            
            # User doesn't have a Stripe customer ID, create a new one
            return StripeCustomerService.create_customer(user)
            
        except stripe.error.StripeError as e:
            logger.error(f"Error getting/creating Stripe customer for user {user.id}: {str(e)}")
            raise
    
    @staticmethod
    def delete_customer(user):
        """
        Delete a Stripe customer.
        
        Args:
            user: User whose Stripe customer should be deleted
            
        Returns:
            bool: True if successful, False otherwise
            
        Raises:
            stripe.error.StripeError: If Stripe API call fails
        """
        try:
            if not user.stripe_customer_id:
                logger.warning(f"User {user.id} has no Stripe customer ID to delete")
                return False
                
            # Delete the customer in Stripe
            stripe.Customer.delete(user.stripe_customer_id)
            
            # Update user to remove Stripe customer ID
            with transaction.atomic():
                user.stripe_customer_id = None
                user.save(update_fields=['stripe_customer_id'])
                
            logger.info(f"Deleted Stripe customer for user {user.id}")
            return True
            
        except stripe.error.StripeError as e:
            logger.error(f"Error deleting Stripe customer for user {user.id}: {str(e)}")
            raise
            
    @staticmethod
    def update_customer(user):
        """
        Update Stripe customer information for a user.
        
        Args:
            user: User whose Stripe customer should be updated
            
        Returns:
            bool: True if successful, False otherwise
            
        Raises:
            stripe.error.StripeError: If Stripe API call fails
        """
        try:
            if not user.stripe_customer_id:
                logger.warning(f"User {user.id} has no Stripe customer ID to update")
                return False
            
            # Update the customer in Stripe
            stripe.Customer.modify(
                user.stripe_customer_id,
                email=user.email,
                name=getattr(user.profile, 'full_name', None) or user.email,
                metadata={
                    'user_id': str(user.id),
                    'profile_type': getattr(user.profile, 'profile_type', None) or 'Unknown'
                }
            )
            
            logger.info(f"Updated Stripe customer for user {user.id}")
            return True
            
        except stripe.error.StripeError as e:
            logger.error(f"Error updating Stripe customer for user {user.id}: {str(e)}")
            raise

class StripeProductService:
    """
    Service for managing Stripe product operations.
    Handles product and price retrieval.
    """
    
    @staticmethod
    def get_subscription_price_id(plan_type):
        """
        Get the Stripe price ID for a subscription plan.
        
        Args:
            plan_type: Type of subscription plan ('candidate', 'employer', or 'premium')
            
        Returns:
            str: Stripe price ID
            
        Raises:
            ValueError: If plan_type is invalid
        """
        if plan_type not in settings.STRIPE_PRODUCTS['subscription_plans']:
            raise ValueError(f"Invalid subscription plan type: {plan_type}")
            
        return settings.STRIPE_PRODUCTS['subscription_plans'][plan_type]['price_id']
    
    @staticmethod
    def get_credit_package_price_id(package_size):
        """
        Get the Stripe price ID for a credit package.
        
        Args:
            package_size: Size of credit package ('small', 'medium', or 'large')
            
        Returns:
            str: Stripe price ID
            
        Raises:
            ValueError: If package_size is invalid
        """
        if package_size not in settings.STRIPE_PRODUCTS['credit_packages']:
            raise ValueError(f"Invalid credit package size: {package_size}")
            
        return settings.STRIPE_PRODUCTS['credit_packages'][package_size]['price_id']
    
    @staticmethod
    def get_monthly_credits(plan_type):
        """
        Get the number of monthly credits for a subscription plan.
        
        Args:
            plan_type: Type of subscription plan ('candidate', 'employer', or 'premium')
            
        Returns:
            int: Number of monthly credits
            
        Raises:
            ValueError: If plan_type is invalid
        """
        if plan_type not in settings.STRIPE_PRODUCTS['subscription_plans']:
            raise ValueError(f"Invalid subscription plan type: {plan_type}")
            
        return settings.STRIPE_PRODUCTS['subscription_plans'][plan_type]['monthly_credits']
    
    @staticmethod
    def get_package_credits(package_size):
        """
        Get the number of credits in a package.
        
        Args:
            package_size: Size of credit package ('small', 'medium', or 'large')
            
        Returns:
            int: Number of credits
            
        Raises:
            ValueError: If package_size is invalid
        """
        if package_size not in settings.STRIPE_PRODUCTS['credit_packages']:
            raise ValueError(f"Invalid credit package size: {package_size}")
            
        return settings.STRIPE_PRODUCTS['credit_packages'][package_size]['credits']
        
        
class StripePaymentService:
    """
    Service for managing Stripe one-time payment operations.
    Handles payment intents, checkout sessions, and payment processing for one-time purchases.
    """
    
    @staticmethod
    def create_checkout_session(user, package, success_url, cancel_url):
        """
        Create a Stripe checkout session for a one-time credit package purchase.
        
        Args:
            user: User object for whom to create the checkout session
            package: CreditPackage object to purchase
            success_url: URL to redirect to on successful checkout
            cancel_url: URL to redirect to if checkout is canceled
            
        Returns:
            dict: Session data including checkout URL
            
        Raises:
            stripe.error.StripeError: If Stripe API call fails
        """
        try:
            # Get customer ID (create if doesn't exist)
            customer_id = StripeCustomerService.get_or_create_customer(user)
            
            # Create checkout session
            session = stripe.checkout.Session.create(
                customer=customer_id,
                payment_method_types=['card'],
                line_items=[{
                    'price': package.stripe_price_id,
                    'quantity': 1
                }],
                mode='payment',
                success_url=success_url,
                cancel_url=cancel_url,
                client_reference_id=str(user.id),
                metadata={
                    'user_id': str(user.id),
                    'package_id': str(package.id),
                    'credits': package.credits,
                    'price': str(package.price),
                    'currency': package.currency,
                }
            )
            
            logger.info(f"Created one-time payment checkout session {session.id} for user {user.id}, package {package.name}")
            
            return {
                'session_id': session.id,
                'checkout_url': session.url
            }
            
        except stripe.error.StripeError as e:
            logger.error(f"Error creating one-time payment checkout session for user {user.id}, package {package.name}: {str(e)}")
            raise
            
    @staticmethod
    def handle_checkout_session_completed(session_id):
        """
        Handle a completed checkout session for a one-time payment.
        
        Args:
            session_id: ID of the Stripe checkout session
            
        Returns:
            dict: Payment data for processing
            
        Raises:
            stripe.error.StripeError: If Stripe API call fails
        """
        try:
            # Retrieve the checkout session
            session = stripe.checkout.Session.retrieve(
                session_id,
                expand=['payment_intent', 'customer']
            )
            
            # Extract payment information
            payment_intent_id = session.payment_intent.id if session.payment_intent else None
            customer_id = session.customer.id if session.customer else None
            user_id = session.metadata.get('user_id') or session.client_reference_id
            package_id = session.metadata.get('package_id')
            credits = session.metadata.get('credits')
            
            if not user_id or not package_id:
                logger.error(f"Missing user_id or package_id in checkout session {session_id}")
                raise ValueError(f"Missing user_id or package_id in checkout session {session_id}")
                
            # Get payment details
            payment_data = {
                'payment_intent_id': payment_intent_id,
                'stripe_customer_id': customer_id,
                'user_id': user_id,
                'package_id': package_id,
                'credits': int(credits) if credits else None,
                'status': 'completed',
                'receipt_url': session.payment_intent.charges.data[0].receipt_url if session.payment_intent and session.payment_intent.charges.data else None,
                'payment_method': session.payment_intent.payment_method if session.payment_intent else None
            }
            
            logger.info(f"Processed one-time payment checkout session {session_id} for user {user_id}, package {package_id}")
            
            return payment_data
            
        except stripe.error.StripeError as e:
            logger.error(f"Error handling one-time payment checkout session {session_id}: {str(e)}")
            raise
            
    @staticmethod
    def create_development_mode_payment(user, package):
        """
        Create a one-time payment in development mode without requiring a real Stripe checkout.
        This is for testing purposes only and shouldn't be used in production.
        
        Args:
            user: User object for whom to create the payment
            package: CreditPackage object to purchase
            
        Returns:
            dict: Payment data for processing
            
        Raises:
            ValueError: If not in development mode
        """
        if not DEVELOPMENT_MODE:
            raise ValueError("Development mode payment creation is only available in development environment")
            
        try:
            # Get customer ID (create if doesn't exist)
            customer_id = StripeCustomerService.get_or_create_customer(user)
            
            # Create a "fake" payment intent ID
            payment_intent_id = f"dev_pi_{package.name.lower().replace(' ', '_')}_{user.id}"
            
            # Return payment data
            payment_data = {
                'payment_intent_id': payment_intent_id,
                'stripe_customer_id': customer_id,
                'user_id': str(user.id),
                'package_id': str(package.id),
                'credits': package.credits,
                'status': 'completed',
                'receipt_url': None,
                'payment_method': 'dev_card'
            }
            
            logger.info(f"Created development mode one-time payment for user {user.id}, package {package.name}")
            
            return payment_data
            
        except Exception as e:
            logger.error(f"Error creating development mode one-time payment for user {user.id}, package {package.name}: {str(e)}")
            raise


class StripeSubscriptionService:
    """
    Service for managing Stripe subscription operations.
    Handles creating checkout sessions, managing subscriptions, and processing webhooks.
    """
    
    @staticmethod
    def create_checkout_session(user, plan_type, success_url, cancel_url):
        """
        Create a Stripe checkout session for a new subscription.
        
        Args:
            user: User object for whom to create the subscription checkout
            plan_type: Type of subscription plan ('candidate', 'employer', or 'premium')
            success_url: URL to redirect to on successful checkout
            cancel_url: URL to redirect to if checkout is canceled
            
        Returns:
            dict: Session data including checkout URL
            
        Raises:
            stripe.error.StripeError: If Stripe API call fails
            ValueError: If plan_type is invalid
        """
        try:
            # Get customer ID (create if doesn't exist)
            customer_id = StripeCustomerService.get_or_create_customer(user)
            
            # Get price ID for the plan
            price_id = StripeProductService.get_subscription_price_id(plan_type.lower())
            
            # Create checkout session
            session = stripe.checkout.Session.create(
                customer=customer_id,
                payment_method_types=['card'],
                line_items=[{
                    'price': price_id,
                    'quantity': 1
                }],
                mode='subscription',
                success_url=success_url,
                cancel_url=cancel_url,
                client_reference_id=str(user.id),
                metadata={
                    'user_id': str(user.id),
                    'plan_type': plan_type,
                    'is_new_subscription': 'true'
                },
                subscription_data={
                    'metadata': {
                        'user_id': str(user.id),
                        'plan_type': plan_type
                    }
                }
            )
            
            logger.info(f"Created checkout session {session.id} for user {user.id}, plan {plan_type}")
            
            return {
                'session_id': session.id,
                'checkout_url': session.url
            }
            
        except stripe.error.StripeError as e:
            logger.error(f"Error creating checkout session for user {user.id}, plan {plan_type}: {str(e)}")
            raise
    
    @staticmethod
    def create_customer_portal_session(user, return_url):
        """
        Create a Stripe customer portal session for managing subscriptions.
        
        Args:
            user: User object for whom to create the portal session
            return_url: URL to redirect to when the customer leaves the portal
            
        Returns:
            dict: Session data including portal URL
            
        Raises:
            stripe.error.StripeError: If Stripe API call fails
            ValueError: If user doesn't have a Stripe customer ID
        """
        try:
            if not user.stripe_customer_id:
                raise ValueError(f"User {user.id} does not have a Stripe customer ID")
                
            # Create customer portal session
            session = stripe.billing_portal.Session.create(
                customer=user.stripe_customer_id,
                return_url=return_url,
                configuration=settings.STRIPE_PORTAL_CONFIGURATION_ID if hasattr(settings, 'STRIPE_PORTAL_CONFIGURATION_ID') else None
            )
            
            logger.info(f"Created customer portal session for user {user.id}")
            
            return {
                'session_id': session.id,
                'portal_url': session.url
            }
            
        except stripe.error.StripeError as e:
            logger.error(f"Error creating customer portal session for user {user.id}: {str(e)}")
            raise
    
    @staticmethod
    def handle_checkout_session_completed(session_id, auto_commit=False):
        """
        Handle a completed checkout session, creating or updating the subscription.
        
        Args:
            session_id: ID of the Stripe checkout session
            auto_commit: Whether to automatically create/update the subscription in the database
                         or just return the data for manual processing
            
        Returns:
            dict: Subscription data for processing
            
        Raises:
            stripe.error.StripeError: If Stripe API call fails
        """
        try:
            # Retrieve the checkout session
            session = stripe.checkout.Session.retrieve(
                session_id,
                expand=['subscription', 'customer']
            )
            
            # Extract subscription information
            subscription_id = session.subscription.id
            customer_id = session.customer.id
            user_id = session.metadata.get('user_id') or session.client_reference_id
            plan_type = session.metadata.get('plan_type')
            
            if not user_id or not plan_type:
                logger.error(f"Missing user_id or plan_type in checkout session {session_id}")
                raise ValueError(f"Missing user_id or plan_type in checkout session {session_id}")
                
            # Get subscription details
            subscription_data = {
                'stripe_subscription_id': subscription_id,
                'stripe_customer_id': customer_id,
                'user_id': user_id,
                'plan_type': plan_type,
                'status': 'Active',
                'current_period_end': session.subscription.current_period_end,
                'is_new_subscription': session.metadata.get('is_new_subscription') == 'true'
            }
            
            logger.info(f"Processed checkout session {session_id} for user {user_id}, plan {plan_type}")
            
            return subscription_data
            
        except stripe.error.StripeError as e:
            logger.error(f"Error handling checkout session {session_id}: {str(e)}")
            raise
    
    @staticmethod
    def handle_subscription_updated(subscription_id, auto_commit=False):
        """
        Handle an updated subscription event, updating the subscription in the database.
        
        Args:
            subscription_id: ID of the Stripe subscription
            auto_commit: Whether to automatically update the subscription in the database
                         or just return the data for manual processing
            
        Returns:
            dict: Subscription data for processing
            
        Raises:
            stripe.error.StripeError: If Stripe API call fails
        """
        try:
            # Retrieve the subscription
            subscription = stripe.Subscription.retrieve(
                subscription_id,
                expand=['customer', 'items.data.price.product']
            )
            
            # Extract user ID from metadata
            user_id = subscription.metadata.get('user_id')
            if not user_id:
                logger.error(f"Missing user_id in subscription {subscription_id}")
                raise ValueError(f"Missing user_id in subscription {subscription_id}")
                
            # Determine plan type from product
            product_id = subscription.items.data[0].price.product.id
            plan_type = None
            for pt, data in settings.STRIPE_PRODUCTS['subscription_plans'].items():
                if data['product_id'] == product_id:
                    plan_type = pt.capitalize()
                    break
                    
            if not plan_type:
                logger.error(f"Could not determine plan type for subscription {subscription_id}")
                raise ValueError(f"Could not determine plan type for subscription {subscription_id}")
                
            # Map Stripe status to our status
            status_map = {
                'active': 'Active',
                'past_due': 'Past Due',
                'unpaid': 'Unpaid',
                'canceled': 'Canceled',
                'incomplete': 'Unpaid',
                'incomplete_expired': 'Canceled',
                'trialing': 'Active',
                'paused': 'Past Due'
            }
            
            status = status_map.get(subscription.status, 'Active')
            
            # Get subscription details
            subscription_data = {
                'stripe_subscription_id': subscription_id,
                'stripe_customer_id': subscription.customer.id,
                'user_id': user_id,
                'plan_type': plan_type,
                'status': status,
                'current_period_end': subscription.current_period_end,
                'is_new_subscription': False,
                'canceled_at': subscription.canceled_at
            }
            
            logger.info(f"Processed subscription updated {subscription_id} for user {user_id}, status {status}")
            
            return subscription_data
            
        except stripe.error.StripeError as e:
            logger.error(f"Error handling subscription update {subscription_id}: {str(e)}")
            raise
    
    @staticmethod
    def handle_webhook_event(payload, signature_header, webhook_secret=None):
        """
        Handle a webhook event from Stripe.
        
        Args:
            payload: Raw request payload (bytes)
            signature_header: The Stripe-Signature header
            webhook_secret: The webhook secret for verifying the event (defaults to settings.STRIPE_WEBHOOK_SECRET)
            
        Returns:
            dict: Event data for processing
            
        Raises:
            stripe.error.SignatureVerificationError: If signature verification fails
            ValueError: If event type is not supported
        """
        if webhook_secret is None:
            webhook_secret = settings.STRIPE_WEBHOOK_SECRET
            
        try:
            # Verify the event
            event = stripe.Webhook.construct_event(
                payload, signature_header, webhook_secret
            )
            
            # Handle different event types
            event_type = event['type']
            event_data = {
                'event_id': event['id'],
                'event_type': event_type,
                'created': event['created'],
                'data': {}
            }
            
            if event_type == 'checkout.session.completed':
                session_id = event['data']['object']['id']
                event_data['data'] = StripeSubscriptionService.handle_checkout_session_completed(session_id)
                
            elif event_type in [
                'customer.subscription.created',
                'customer.subscription.updated',
                'customer.subscription.deleted'
            ]:
                subscription_id = event['data']['object']['id']
                event_data['data'] = StripeSubscriptionService.handle_subscription_updated(subscription_id)
                
            else:
                logger.warning(f"Unhandled webhook event type: {event_type}")
                event_data['data'] = event['data']['object']
                
            logger.info(f"Processed webhook event {event['id']} of type {event_type}")
            
            return event_data
            
        except stripe.error.SignatureVerificationError as e:
            logger.error(f"Signature verification failed for webhook: {str(e)}")
            raise
        except Exception as e:
            logger.error(f"Error processing webhook: {str(e)}")
            raise
    
    @staticmethod
    def create_development_mode_subscription(user, plan_type):
        """
        Create a subscription in development mode without requiring a real Stripe checkout.
        This is for testing purposes only and shouldn't be used in production.
        
        Args:
            user: User object for whom to create the subscription
            plan_type: Type of subscription plan ('candidate', 'employer', or 'premium')
            
        Returns:
            dict: Subscription data for processing
            
        Raises:
            ValueError: If plan_type is invalid
        """
        if not DEVELOPMENT_MODE:
            raise ValueError("Development mode subscription creation is only available in development environment")
            
        try:
            # Get customer ID (create if doesn't exist)
            customer_id = StripeCustomerService.get_or_create_customer(user)
            
            # Assuming we're running in development mode, create a "fake" subscription
            subscription_data = {
                'stripe_subscription_id': f"dev_{plan_type.lower()}_{user.id}",
                'stripe_customer_id': customer_id,
                'user_id': str(user.id),
                'plan_type': plan_type,
                'status': 'Active',
                'current_period_end': int((timezone.now() + timezone.timedelta(days=30)).timestamp()),
                'is_new_subscription': True
            }
            
            logger.info(f"Created development mode subscription for user {user.id}, plan {plan_type}")
            
            return subscription_data
            
        except Exception as e:
            logger.error(f"Error creating development mode subscription for user {user.id}, plan {plan_type}: {str(e)}")
            raise