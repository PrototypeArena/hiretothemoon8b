from django.test import TestCase
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.utils import timezone
from rest_framework.test import APIClient
from rest_framework import status
import uuid
from .models import (
    SubscriptionPlan, UserSubscription, 
    SubscriptionHistory, CreditPackage, CreditPurchase
)
from .services import create_subscription

User = get_user_model()


class SubscriptionAPITests(TestCase):
    """
    Test cases for subscription API endpoints.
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
        self.candidate_plan = SubscriptionPlan.objects.create(
            id=uuid.uuid4(),
            name='Candidate Plan',
            plan_type='Candidate',
            description='Test candidate plan',
            price='9.99',
            currency='USD',
            billing_cycle='monthly',
            monthly_credits=15,
            can_access_candidate_analysis=True,
            can_access_employer_analysis=False,
            can_purchase_additional_credits=False
        )
        
        self.employer_plan = SubscriptionPlan.objects.create(
            id=uuid.uuid4(),
            name='Employer Plan',
            plan_type='Employer',
            description='Test employer plan',
            price='19.99',
            currency='USD',
            billing_cycle='monthly',
            monthly_credits=25,
            can_access_candidate_analysis=False,
            can_access_employer_analysis=True,
            can_purchase_additional_credits=False
        )
        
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
        
        # Create a test subscription for the user
        self.subscription = create_subscription(
            user=self.user,
            plan=self.candidate_plan
        )
        
        # Set up the API client
        self.client = APIClient()
    
    def authenticate(self):
        """
        Authenticate the test client.
        """
        self.client.force_authenticate(user=self.user)
    
    def test_list_subscription_plans(self):
        """
        Test the subscription plans list endpoint.
        """
        self.authenticate()
        url = reverse('subscriptionplan-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 3)  # We have 3 plans
    
    def test_get_user_subscription(self):
        """
        Test retrieving the user's current subscription.
        """
        self.authenticate()
        url = reverse('my-subscription')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['plan']['id'], str(self.candidate_plan.id))
        self.assertEqual(response.data['status'], 'Active')
    
    def test_change_subscription_plan(self):
        """
        Test changing the user's subscription plan.
        """
        self.authenticate()
        url = reverse('change-plan')
        data = {
            'plan_id': str(self.employer_plan.id)
        }
        response = self.client.post(url, data, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue('subscription' in response.data)
        self.assertEqual(response.data['subscription']['plan']['id'], str(self.employer_plan.id))
        
        # Verify the subscription was actually updated in the database
        updated_subscription = UserSubscription.objects.get(user=self.user)
        self.assertEqual(updated_subscription.plan.id, self.employer_plan.id)
    
    def test_cancel_subscription(self):
        """
        Test canceling the user's subscription.
        """
        self.authenticate()
        url = reverse('cancel-subscription')
        response = self.client.post(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue('subscription' in response.data)
        self.assertEqual(response.data['subscription']['status'], 'Canceled')
        
        # Verify the subscription was actually canceled in the database
        updated_subscription = UserSubscription.objects.get(user=self.user)
        self.assertEqual(updated_subscription.status, 'Canceled')
    
    def test_reactivate_subscription(self):
        """
        Test reactivating a canceled subscription.
        """
        # First, cancel the subscription
        self.subscription.status = 'Canceled'
        self.subscription.save()
        
        self.authenticate()
        url = reverse('reactivate-subscription')
        response = self.client.post(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue('subscription' in response.data)
        self.assertEqual(response.data['subscription']['status'], 'Active')
        
        # Verify the subscription was actually reactivated in the database
        updated_subscription = UserSubscription.objects.get(user=self.user)
        self.assertEqual(updated_subscription.status, 'Active')
    
    def test_subscription_history(self):
        """
        Test retrieving the user's subscription history.
        """
        self.authenticate()
        url = reverse('subscription-history')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # There should be at least one entry (from subscription creation)
        self.assertTrue(len(response.data) > 0)
    
    def test_credit_packages(self):
        """
        Test retrieving available credit packages.
        """
        # Change to premium plan to allow credit purchases
        self.subscription.plan = self.premium_plan
        self.subscription.save()
        
        self.authenticate()
        url = reverse('creditpackage-list')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)  # We have 1 credit package
        
    def test_credit_purchase_not_allowed(self):
        """
        Test that users with non-premium plans cannot purchase credits.
        """
        self.authenticate()
        url = reverse('credit-purchase')
        data = {
            'package_id': str(self.credit_package.id)
        }
        response = self.client.post(url, data, format='json')
        
        # Should return forbidden since candidate plan can't purchase credits
        self.assertEqual(response.status_code, status.HTTP_403_FORBIDDEN)
        
    def test_credit_purchase_initiate(self):
        """
        Test initiating a credit purchase.
        """
        # Change to premium plan to allow credit purchases
        self.subscription.plan = self.premium_plan
        self.subscription.save()
        
        self.authenticate()
        url = reverse('credit-purchase')
        data = {
            'package_id': str(self.credit_package.id)
        }
        response = self.client.post(url, data, format='json')
        
        # Should return success
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue('success' in response.data)
        self.assertTrue(response.data['success'])
        
        # Check that a pending purchase was created
        self.assertTrue(CreditPurchase.objects.filter(
            user=self.user,
            package=self.credit_package,
            status='completed'  # In development mode, purchases are completed immediately
        ).exists())
        
    def test_credit_purchase_success(self):
        """
        Test the credit purchase success endpoint.
        """
        # Change to premium plan to allow credit purchases
        self.subscription.plan = self.premium_plan
        self.subscription.save()
        
        # Create a pending purchase
        purchase = CreditPurchase.objects.create(
            user=self.user,
            package=self.credit_package,
            credits=self.credit_package.credits,
            amount_paid=self.credit_package.price,
            currency=self.credit_package.currency,
            status='pending'
        )
        
        self.authenticate()
        url = reverse('credit-purchase-success-with-id', args=[purchase.id])
        response = self.client.get(url)
        
        # Should return success
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertTrue('success' in response.data)
        self.assertTrue(response.data['success'])
        
        # Verify the purchase was completed
        purchase.refresh_from_db()
        self.assertEqual(purchase.status, 'completed')
        
        # Verify the credits were allocated to the user's subscription
        self.subscription.refresh_from_db()
        self.assertEqual(self.subscription.purchased_credits, self.credit_package.credits)
        
    def test_credit_purchase_history(self):
        """
        Test retrieving the user's credit purchase history.
        """
        # Change to premium plan to allow credit purchases
        self.subscription.plan = self.premium_plan
        self.subscription.save()
        
        # Create a completed purchase
        purchase = CreditPurchase.objects.create(
            user=self.user,
            package=self.credit_package,
            credits=self.credit_package.credits,
            amount_paid=self.credit_package.price,
            currency=self.credit_package.currency,
            status='completed',
            completed_at=timezone.now()
        )
        
        self.authenticate()
        url = reverse('credit-purchase-history')
        response = self.client.get(url)
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)  # We have 1 credit purchase