"""
Tests for Stripe webhook handlers.

This module contains tests for the various Stripe webhook handlers,
ensuring they process events correctly and update the database accordingly.
"""

from django.test import TestCase, RequestFactory
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.utils import timezone
from rest_framework import status
import uuid
import json
from unittest.mock import patch, MagicMock

from subscriptions.models import (
    SubscriptionPlan, UserSubscription, CreditPackage, CreditPurchase
)
from subscriptions.services import create_subscription
from subscriptions import webhooks
from credits.models import CreditTransaction, CreditBalance
from credits.services import CreditService

User = get_user_model()


class WebhookTestCase(TestCase):
    """
    Base test case for webhook tests.
    Sets up common test data and utility methods.
    """
    
    def setUp(self):
        """
        Set up test data.
        """
        # Create test users
        self.user = User.objects.create_user(
            email='testuser@example.com',
            password='testpassword123'
        )
        
        # Create test subscription plans
        self.premium_plan = SubscriptionPlan.objects.create(
            id=uuid.uuid4(),
            name='Premium Plan',
            plan_type='Premium',
            description='Test premium plan',
            price='29.99',
            currency='USD',
            billing_cycle='monthly',
            monthly_credits=40,
            can_access_candidate_analysis=True,
            can_access_employer_analysis=True,
            can_purchase_additional_credits=True
        )
        
        # Create a test credit package
        self.credit_package = CreditPackage.objects.create(
            id=uuid.uuid4(),
            name='Test Package',
            description='Test credit package',
            credits=10,
            price='9.99',
            currency='USD'
        )
        
        # Set up the request factory
        self.factory = RequestFactory()
        
    def create_subscription(self, user, plan):
        """
        Helper method to create a subscription.
        """
        return create_subscription(
            user=user,
            plan=plan,
            stripe_subscription_id=f'sub_test_{uuid.uuid4().hex}'
        )
        
    def create_pending_purchase(self, user, package):
        """
        Helper method to create a pending purchase.
        """
        return CreditPurchase.objects.create(
            user=user,
            package=package,
            credits=package.credits,
            amount_paid=package.price,
            currency=package.currency,
            status='pending'
        )
        
    def create_mock_event(self, event_type, data):
        """
        Helper method to create a mock Stripe event.
        """
        return {
            'id': f'evt_test_{uuid.uuid4().hex}',
            'type': event_type,
            'created': int(timezone.now().timestamp()),
            'data': {
                'object': data
            }
        }


class CheckoutSessionCompletedTest(WebhookTestCase):
    """
    Tests for the checkout.session.completed event handler.
    """
    
    def test_subscription_checkout(self):
        """
        Test handling a completed subscription checkout.
        """
        # Create a mock checkout session
        session_data = {
            'id': f'cs_test_{uuid.uuid4().hex}',
            'mode': 'subscription',
            'client_reference_id': str(self.user.id),
            'metadata': {
                'user_id': str(self.user.id),
                'plan_type': 'Premium'
            }
        }
        
        # Create a mock event
        event = self.create_mock_event('checkout.session.completed', session_data)
        
        # Create a mock request
        request = self.factory.post('/api/v1/subscriptions/webhook/')
        
        # Mock the Stripe service
        with patch('subscriptions.webhooks.StripeSubscriptionService') as mock_service:
            # Configure the mock to return subscription data
            mock_service.handle_checkout_session_completed.return_value = {
                'user_id': str(self.user.id),
                'plan_type': 'Premium',
                'stripe_subscription_id': f'sub_test_{uuid.uuid4().hex}',
                'stripe_customer_id': f'cus_test_{uuid.uuid4().hex}',
                'status': 'Active',
                'current_period_end': int((timezone.now() + timezone.timedelta(days=30)).timestamp()),
                'is_new_subscription': True
            }
            
            # Call the handler
            result = webhooks.handle_checkout_session_completed(event, request)
            
            # Check the result
            self.assertEqual(result['status'], 'success')
            
            # Verify the subscription was created
            subscription = UserSubscription.objects.filter(user=self.user).first()
            self.assertIsNotNone(subscription)
            self.assertEqual(subscription.plan.plan_type, 'Premium')
            self.assertEqual(subscription.status, 'Active')
    
    def test_payment_checkout(self):
        """
        Test handling a completed payment checkout.
        """
        # Create a subscription for the user (required for credit purchases)
        subscription = self.create_subscription(self.user, self.premium_plan)
        
        # Create a pending purchase
        purchase = self.create_pending_purchase(self.user, self.credit_package)
        
        # Create a mock checkout session
        session_data = {
            'id': f'cs_test_{uuid.uuid4().hex}',
            'mode': 'payment',
            'client_reference_id': str(self.user.id),
            'metadata': {
                'user_id': str(self.user.id),
                'package_id': str(self.credit_package.id)
            }
        }
        
        # Create a mock event
        event = self.create_mock_event('checkout.session.completed', session_data)
        
        # Create a mock request
        request = self.factory.post('/api/v1/subscriptions/webhook/')
        
        # Mock the Stripe payment service
        with patch('subscriptions.webhooks.StripePaymentService') as mock_service:
            # Configure the mock to return payment data
            mock_service.handle_checkout_session_completed.return_value = {
                'payment_intent_id': f'pi_test_{uuid.uuid4().hex}',
                'stripe_customer_id': f'cus_test_{uuid.uuid4().hex}',
                'user_id': str(self.user.id),
                'package_id': str(self.credit_package.id),
                'credits': self.credit_package.credits,
                'status': 'completed',
                'receipt_url': 'https://example.com/receipt',
                'payment_method': 'card'
            }
            
            # Call the handler
            result = webhooks.handle_checkout_session_completed(event, request)
            
            # Check the result
            self.assertEqual(result['status'], 'success')
            
            # Verify the purchase was completed
            purchase.refresh_from_db()
            self.assertEqual(purchase.status, 'completed')
            self.assertIsNotNone(purchase.completed_at)
            
            # Verify the credits were allocated
            subscription.refresh_from_db()
            self.assertEqual(subscription.purchased_credits, self.credit_package.credits)


class InvoicePaidTest(WebhookTestCase):
    """
    Tests for the invoice.paid event handler.
    """
    
    def test_invoice_paid(self):
        """
        Test handling an invoice.paid event for subscription renewal.
        """
        # Create a subscription for the user
        subscription = self.create_subscription(self.user, self.premium_plan)
        
        # Initialize credit balance
        CreditService.allocate_subscription_credits(
            user=self.user,
            amount=self.premium_plan.monthly_credits,
            subscription=subscription
        )
        
        # Use some credits
        subscription.current_period_credits_used = 10
        subscription.save()
        
        # Create a mock invoice
        invoice_data = {
            'id': f'in_test_{uuid.uuid4().hex}',
            'customer': f'cus_test_{uuid.uuid4().hex}',
            'subscription': subscription.stripe_subscription_id,
            'period_end': int((timezone.now() + timezone.timedelta(days=30)).timestamp())
        }
        
        # Create a mock event
        event = self.create_mock_event('invoice.paid', invoice_data)
        
        # Create a mock request
        request = self.factory.post('/api/v1/subscriptions/webhook/')
        
        # Call the handler
        result = webhooks.handle_invoice_paid(event, request)
        
        # Check the result
        self.assertEqual(result['status'], 'success')
        
        # Verify the subscription was updated
        subscription.refresh_from_db()
        self.assertEqual(subscription.current_period_credits, self.premium_plan.monthly_credits)
        self.assertEqual(subscription.current_period_credits_used, 0)
        
        # Verify a credit transaction was created
        transactions = CreditTransaction.objects.filter(
            user=self.user,
            transaction_type='allocation',
            source='subscription'
        )
        self.assertTrue(transactions.exists())


class InvoicePaymentFailedTest(WebhookTestCase):
    """
    Tests for the invoice.payment_failed event handler.
    """
    
    def test_invoice_payment_failed(self):
        """
        Test handling an invoice.payment_failed event for subscription.
        """
        # Create a subscription for the user
        subscription = self.create_subscription(self.user, self.premium_plan)
        
        # Create a mock invoice
        invoice_data = {
            'id': f'in_test_{uuid.uuid4().hex}',
            'customer': f'cus_test_{uuid.uuid4().hex}',
            'subscription': subscription.stripe_subscription_id,
            'attempt_count': 1,
            'next_payment_attempt': int((timezone.now() + timezone.timedelta(days=3)).timestamp())
        }
        
        # Create a mock event
        event = self.create_mock_event('invoice.payment_failed', invoice_data)
        
        # Create a mock request
        request = self.factory.post('/api/v1/subscriptions/webhook/')
        
        # Call the handler
        result = webhooks.handle_invoice_payment_failed(event, request)
        
        # Check the result
        self.assertEqual(result['status'], 'success')
        
        # Verify the subscription status was updated
        subscription.refresh_from_db()
        self.assertEqual(subscription.status, 'Past Due')


class SubscriptionUpdatedTest(WebhookTestCase):
    """
    Tests for the customer.subscription.updated event handler.
    """
    
    def test_subscription_status_change(self):
        """
        Test handling a subscription status change.
        """
        # Create a subscription for the user
        subscription = self.create_subscription(self.user, self.premium_plan)
        
        # Create a mock subscription object
        subscription_data = {
            'id': subscription.stripe_subscription_id,
            'customer': f'cus_test_{uuid.uuid4().hex}',
            'status': 'past_due',
            'metadata': {
                'user_id': str(self.user.id)
            }
        }
        
        # Create a mock event
        event = self.create_mock_event('customer.subscription.updated', subscription_data)
        
        # Create a mock request
        request = self.factory.post('/api/v1/subscriptions/webhook/')
        
        # Mock the Stripe service
        with patch('subscriptions.webhooks.StripeSubscriptionService') as mock_service:
            # Configure the mock to return subscription data
            mock_service.handle_subscription_updated.return_value = {
                'user_id': str(self.user.id),
                'plan_type': 'Premium',
                'status': 'Past Due',
                'stripe_subscription_id': subscription.stripe_subscription_id,
                'stripe_customer_id': f'cus_test_{uuid.uuid4().hex}',
                'current_period_end': int((timezone.now() + timezone.timedelta(days=30)).timestamp())
            }
            
            # Call the handler
            result = webhooks.handle_customer_subscription_updated(event, request)
            
            # Check the result
            self.assertEqual(result['status'], 'success')
            self.assertIn('changes', result)
            self.assertIn('status', result['changes'])
            
            # Verify the subscription status was updated
            subscription.refresh_from_db()
            self.assertEqual(subscription.status, 'Past Due')


class SubscriptionDeletedTest(WebhookTestCase):
    """
    Tests for the customer.subscription.deleted event handler.
    """
    
    def test_subscription_deleted(self):
        """
        Test handling a subscription deletion.
        """
        # Create a subscription for the user
        subscription = self.create_subscription(self.user, self.premium_plan)
        
        # Create a mock subscription object
        subscription_data = {
            'id': subscription.stripe_subscription_id,
            'customer': f'cus_test_{uuid.uuid4().hex}',
            'status': 'canceled',
            'metadata': {
                'user_id': str(self.user.id)
            }
        }
        
        # Create a mock event
        event = self.create_mock_event('customer.subscription.deleted', subscription_data)
        
        # Create a mock request
        request = self.factory.post('/api/v1/subscriptions/webhook/')
        
        # Mock the Stripe service
        with patch('subscriptions.webhooks.StripeSubscriptionService') as mock_service:
            # Configure the mock to return subscription data
            mock_service.handle_subscription_updated.return_value = {
                'user_id': str(self.user.id),
                'plan_type': 'Premium',
                'status': 'Canceled',
                'stripe_subscription_id': subscription.stripe_subscription_id,
                'stripe_customer_id': f'cus_test_{uuid.uuid4().hex}',
                'current_period_end': int((timezone.now() + timezone.timedelta(days=30)).timestamp()),
                'canceled_at': int(timezone.now().timestamp())
            }
            
            # Call the handler
            result = webhooks.handle_customer_subscription_deleted(event, request)
            
            # Check the result
            self.assertEqual(result['status'], 'success')
            
            # Verify the subscription was canceled
            subscription.refresh_from_db()
            self.assertEqual(subscription.status, 'Canceled')
            self.assertIsNotNone(subscription.canceled_at)


class WebhookViewTest(WebhookTestCase):
    """
    Tests for the webhook view.
    """
    
    @patch('stripe.Webhook.construct_event')
    def test_webhook_view(self, mock_construct_event):
        """
        Test the webhook view processes events correctly.
        """
        from subscriptions.views import StripeWebhookView
        
        # Create a mock event
        event = self.create_mock_event('checkout.session.completed', {
            'id': f'cs_test_{uuid.uuid4().hex}',
            'mode': 'subscription',
            'client_reference_id': str(self.user.id),
            'metadata': {
                'user_id': str(self.user.id),
                'plan_type': 'Premium'
            }
        })
        
        # Configure the mock to return our event
        mock_construct_event.return_value = event
        
        # Create a request
        url = reverse('stripe-webhook')
        request = self.factory.post(
            url, 
            data=json.dumps(event),
            content_type='application/json',
            HTTP_STRIPE_SIGNATURE='sig_test'
        )
        
        # Mock the webhook handler
        with patch('subscriptions.webhooks.handle_checkout_session_completed') as mock_handler:
            # Configure the mock to return a result
            mock_handler.return_value = {
                'status': 'success',
                'message': 'Test success'
            }
            
            # Create the view and call it
            view = StripeWebhookView()
            response = view.post(request)
            
            # Verify the response
            self.assertEqual(response.status_code, status.HTTP_200_OK)
            self.assertEqual(response.data['status'], 'success')
            
            # Verify the handler was called
            mock_handler.assert_called_once()
            
    @patch('stripe.Webhook.construct_event')
    def test_idempotent_processing(self, mock_construct_event):
        """
        Test that events are processed idempotently.
        """
        from subscriptions.views import StripeWebhookView
        
        # Create a mock event with a fixed ID for testing
        event_id = f'evt_test_idempotency_{uuid.uuid4().hex}'
        event = {
            'id': event_id,
            'type': 'checkout.session.completed',
            'created': int(timezone.now().timestamp()),
            'data': {
                'object': {
                    'id': f'cs_test_{uuid.uuid4().hex}',
                    'mode': 'subscription'
                }
            }
        }
        
        # Configure the mock to return our event
        mock_construct_event.return_value = event
        
        # Create a request
        url = reverse('stripe-webhook')
        request = self.factory.post(
            url, 
            data=json.dumps(event),
            content_type='application/json',
            HTTP_STRIPE_SIGNATURE='sig_test'
        )
        
        # Mock the webhook handler
        with patch('subscriptions.webhooks.handle_checkout_session_completed') as mock_handler:
            # Configure the mock to return a result
            mock_handler.return_value = {
                'status': 'success',
                'message': 'Test success'
            }
            
            # Create the view and call it
            view = StripeWebhookView()
            
            # First call should process the event
            response1 = view.post(request)
            self.assertEqual(response1.status_code, status.HTTP_200_OK)
            self.assertEqual(response1.data['status'], 'success')
            mock_handler.assert_called_once()
            
            # Reset the mock for the second call
            mock_handler.reset_mock()
            
            # Second call should skip processing
            response2 = view.post(request)
            self.assertEqual(response2.status_code, status.HTTP_200_OK)
            self.assertEqual(response2.data['status'], 'success')
            self.assertEqual(response2.data['message'], 'Event already processed')
            mock_handler.assert_not_called()  # Handler should not be called again