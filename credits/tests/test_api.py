from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from django.contrib.auth import get_user_model
from django.utils import timezone
from decimal import Decimal
from datetime import timedelta

from credits.models import CreditTransaction, CreditBalance, CreditReservation
from credits.services import CreditService
from subscriptions.models import SubscriptionPlan, UserSubscription

User = get_user_model()


class CreditAPITestCase(TestCase):
    """Test case for the credit API endpoints."""
    
    def setUp(self):
        """Set up test data."""
        # Create test users
        self.regular_user = User.objects.create_user(
            email='regular@example.com',
            password='password123',
            profile_type='Candidate'
        )
        
        self.premium_user = User.objects.create_user(
            email='premium@example.com',
            password='password123',
            profile_type='Premium'
        )
        
        # Create subscription plans
        self.regular_plan = SubscriptionPlan.objects.create(
            name='Candidate Plan',
            slug='candidate',
            price=Decimal('9.99'),
            included_credits=15,
            role='candidate'
        )
        
        self.premium_plan = SubscriptionPlan.objects.create(
            name='Premium Plan',
            slug='premium',
            price=Decimal('29.99'),
            included_credits=40,
            role='premium'
        )
        
        # Create subscriptions
        self.regular_subscription = UserSubscription.objects.create(
            user=self.regular_user,
            plan=self.regular_plan,
            status='active',
            current_period_start=timezone.now(),
            current_period_end=timezone.now() + timedelta(days=30),
            current_period_credits=15,
            current_period_credits_used=5
        )
        
        self.premium_subscription = UserSubscription.objects.create(
            user=self.premium_user,
            plan=self.premium_plan,
            status='active',
            current_period_start=timezone.now(),
            current_period_end=timezone.now() + timedelta(days=30),
            current_period_credits=40,
            current_period_credits_used=10,
            purchased_credits=20,
            purchased_credits_used=5
        )
        
        # Allocate credits to users
        CreditService.allocate_subscription_credits(
            user=self.regular_user,
            amount=15,
            subscription=self.regular_subscription
        )
        
        CreditService.allocate_subscription_credits(
            user=self.premium_user,
            amount=40,
            subscription=self.premium_subscription
        )
        
        CreditService.allocate_purchased_credits(
            user=self.premium_user,
            amount=20
        )
        
        # Create some transactions
        for i in range(5):
            CreditTransaction.objects.create(
                user=self.regular_user,
                transaction_type='reservation',
                credit_source='subscription',
                amount=-1,
                description=f'Test reservation {i}'
            )
            
            CreditTransaction.objects.create(
                user=self.premium_user,
                transaction_type='reservation',
                credit_source='subscription',
                amount=-1,
                description=f'Test reservation {i}'
            )
        
        # Create a reservation
        CreditService.reserve_credits(
            user=self.regular_user,
            amount=2,
            analysis_type='resume'
        )
        
        CreditService.reserve_credits(
            user=self.premium_user,
            amount=3,
            analysis_type='matching'
        )
        
        # Initialize API client
        self.client = APIClient()
    
    def test_get_balance_unauthenticated(self):
        """Test that unauthenticated users cannot access the balance endpoint."""
        url = reverse('credits:credit-balance')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_get_balance_regular_user(self):
        """Test that regular users can access their balance."""
        self.client.force_authenticate(user=self.regular_user)
        url = reverse('credits:credit-balance')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('subscription_credits_total', response.data)
        self.assertIn('subscription_credits_used', response.data)
        self.assertIn('available_subscription_credits', response.data)
    
    def test_get_balance_premium_user(self):
        """Test that premium users can access their balance with purchased credits."""
        self.client.force_authenticate(user=self.premium_user)
        url = reverse('credits:credit-balance')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('subscription_credits_total', response.data)
        self.assertIn('purchased_credits_total', response.data)
        self.assertGreater(response.data['purchased_credits_total'], 0)
    
    def test_get_history_unauthenticated(self):
        """Test that unauthenticated users cannot access the history endpoint."""
        url = reverse('credits:credit-history')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_get_history_authenticated(self):
        """Test that authenticated users can access their transaction history."""
        self.client.force_authenticate(user=self.regular_user)
        url = reverse('credits:credit-history')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('results', response.data)
        self.assertGreater(len(response.data['results']), 0)
    
    def test_get_history_with_filters(self):
        """Test that users can filter their transaction history."""
        self.client.force_authenticate(user=self.regular_user)
        url = reverse('credits:credit-history')
        response = self.client.get(url, {'transaction_type': 'reservation'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('results', response.data)
        self.assertGreater(len(response.data['results']), 0)
        for transaction in response.data['results']:
            self.assertEqual(transaction['transaction_type'], 'reservation')
    
    def test_get_stats_authenticated(self):
        """Test that authenticated users can access their credit statistics."""
        self.client.force_authenticate(user=self.regular_user)
        url = reverse('credits:credit-stats')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('period', response.data)
        self.assertIn('credits_received', response.data)
        self.assertIn('credits_used', response.data)
        self.assertIn('current_balance', response.data)
    
    def test_get_credit_packages_regular_user(self):
        """Test that regular users cannot access credit packages."""
        self.client.force_authenticate(user=self.regular_user)
        url = reverse('credits:credit-packages')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
    
    def test_get_credit_packages_premium_user(self):
        """Test that premium users can access credit packages."""
        self.client.force_authenticate(user=self.premium_user)
        url = reverse('credits:credit-packages')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIsInstance(response.data, list)
    
    def test_purchase_credits_regular_user(self):
        """Test that regular users cannot purchase credits."""
        self.client.force_authenticate(user=self.regular_user)
        url = reverse('credits:credit-purchase')
        response = self.client.post(url, {'package_id': 'small'})
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
    
    def test_purchase_credits_premium_user(self):
        """Test that premium users can purchase credits."""
        self.client.force_authenticate(user=self.premium_user)
        url = reverse('credits:credit-purchase')
        response = self.client.post(url, {'package_id': 'small'})
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('checkout_url', response.data)
    
    def test_purchase_credits_invalid_package(self):
        """Test validation for invalid package ID."""
        self.client.force_authenticate(user=self.premium_user)
        url = reverse('credits:credit-purchase')
        response = self.client.post(url, {'package_id': 'nonexistent'})
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
    
    def test_get_active_reservations(self):
        """Test that users can get their active reservations."""
        self.client.force_authenticate(user=self.regular_user)
        url = reverse('credits:credit-reservations')
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIsInstance(response.data, list)
        self.assertGreater(len(response.data), 0)