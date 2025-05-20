from decimal import Decimal
from django.test import TestCase
from django.utils import timezone
from django.contrib.auth import get_user_model
from datetime import timedelta

from credits.models import CreditTransaction, CreditBalance, CreditReservation
from credits.services import CreditService
from subscriptions.models import SubscriptionPlan, UserSubscription

User = get_user_model()


class CreditServiceTestCase(TestCase):
    def setUp(self):
        # Create test user
        self.user = User.objects.create_user(
            email='test@example.com',
            password='password123',
            first_name='Test',
            last_name='User'
        )
        
        # Create subscription plan
        self.plan = SubscriptionPlan.objects.create(
            name='Basic Plan',
            slug='basic',
            price=Decimal('19.99'),
            included_credits=100,
            role='candidate'
        )
        
        # Create subscription
        self.subscription = UserSubscription.objects.create(
            user=self.user,
            plan=self.plan,
            status='active',
            current_period_start=timezone.now(),
            current_period_end=timezone.now() + timedelta(days=30)
        )
        
        # Create credit balance
        self.balance = CreditBalance.objects.get(user=self.user)
    
    def test_allocate_subscription_credits(self):
        # Test allocating subscription credits
        initial_credits = self.balance.subscription_credits_total
        
        transaction = CreditService.allocate_subscription_credits(
            user=self.user,
            amount=50,
            subscription=self.subscription,
            description="Test allocation"
        )
        
        # Refresh from database
        self.balance.refresh_from_db()
        
        # Check transaction
        self.assertEqual(transaction.user, self.user)
        self.assertEqual(transaction.transaction_type, 'allocation')
        self.assertEqual(transaction.source, 'subscription')
        self.assertEqual(transaction.amount, 50)
        
        # Check balance
        self.assertEqual(self.balance.subscription_credits_total, initial_credits + 50)
    
    def test_allocate_purchased_credits(self):
        # Test allocating purchased credits
        initial_purchased = self.balance.purchased_credits_total
        
        transaction = CreditService.allocate_purchased_credits(
            user=self.user,
            amount=25,
            description="Test purchase"
        )
        
        # Refresh from database
        self.balance.refresh_from_db()
        
        # Check transaction
        self.assertEqual(transaction.transaction_type, 'allocation')
        self.assertEqual(transaction.source, 'purchase')
        self.assertEqual(transaction.amount, 25)
        
        # Check balance
        self.assertEqual(self.balance.purchased_credits_total, initial_purchased + 25)
    
    def test_reserve_credits(self):
        # Ensure we have enough credits
        CreditService.allocate_subscription_credits(
            user=self.user,
            amount=100,
            subscription=self.subscription
        )
        
        # Reserve credits
        reservation = CreditService.reserve_credits(
            user=self.user,
            amount=10,
            analysis_type='resume'
        )
        
        # Refresh from database
        self.balance.refresh_from_db()
        
        # Check reservation
        self.assertEqual(reservation.user, self.user)
        self.assertEqual(reservation.amount, 10)
        self.assertEqual(reservation.analysis_type, 'resume')
        self.assertEqual(reservation.status, 'pending')
        
        # Check credit balance
        self.assertEqual(self.balance.subscription_credits_used, 10)
    
    def test_reserve_insufficient_credits(self):
        # Try to reserve more credits than available
        with self.assertRaises(ValueError):
            CreditService.reserve_credits(
                user=self.user,
                amount=1000,  # More than available
                analysis_type='resume'
            )
    
    def test_consume_reservation(self):
        # Create reservation first
        CreditService.allocate_subscription_credits(
            user=self.user,
            amount=100,
            subscription=self.subscription
        )
        
        reservation = CreditService.reserve_credits(
            user=self.user,
            amount=15,
            analysis_type='job_description'
        )
        
        # Consume reservation
        transaction = CreditService.consume_reservation(
            reservation_id=reservation.id,
            analysis_id="test-analysis-123"
        )
        
        # Refresh reservation from database
        reservation.refresh_from_db()
        
        # Check reservation status
        self.assertEqual(reservation.status, 'completed')
        self.assertEqual(reservation.analysis_id, "test-analysis-123")
        self.assertIsNotNone(reservation.completed_at)
        
        # Check transaction
        self.assertEqual(transaction.transaction_type, 'consumption')
        self.assertEqual(transaction.source, 'analysis')
        self.assertEqual(transaction.amount, 0)  # Zero-sum transaction
    
    def test_refund_reservation(self):
        # Create reservation first
        CreditService.allocate_subscription_credits(
            user=self.user,
            amount=100,
            subscription=self.subscription
        )
        
        reservation = CreditService.reserve_credits(
            user=self.user,
            amount=20,
            analysis_type='matching'
        )
        
        initial_used = self.balance.subscription_credits_used
        
        # Refund reservation
        transaction = CreditService.refund_reservation(
            reservation_id=reservation.id,
            reason="Test refund"
        )
        
        # Refresh from database
        reservation.refresh_from_db()
        self.balance.refresh_from_db()
        
        # Check reservation status
        self.assertEqual(reservation.status, 'refunded')
        self.assertIsNotNone(reservation.completed_at)
        
        # Check transaction
        self.assertEqual(transaction.transaction_type, 'refund')
        self.assertEqual(transaction.amount, 20)  # Credits returned
        
        # Check balance
        self.assertEqual(self.balance.subscription_credits_used, initial_used - 20)
    
    def test_expire_reservation(self):
        # Create reservation first
        CreditService.allocate_subscription_credits(
            user=self.user,
            amount=100,
            subscription=self.subscription
        )
        
        reservation = CreditService.reserve_credits(
            user=self.user,
            amount=30,
            analysis_type='resume',
            expires_at=timezone.now() - timedelta(minutes=5)  # Already expired
        )
        
        initial_used = self.balance.subscription_credits_used
        
        # Expire reservation
        transaction = CreditService.expire_reservation(
            reservation_id=reservation.id
        )
        
        # Refresh from database
        reservation.refresh_from_db()
        self.balance.refresh_from_db()
        
        # Check reservation status
        self.assertEqual(reservation.status, 'expired')
        self.assertIsNotNone(reservation.completed_at)
        
        # Check transaction
        self.assertEqual(transaction.transaction_type, 'refund')
        self.assertEqual(transaction.source, 'expiration')
        self.assertEqual(transaction.amount, 30)  # Credits returned
        
        # Check balance
        self.assertEqual(self.balance.subscription_credits_used, initial_used - 30)
    
    def test_process_expired_reservations(self):
        # Create some expired reservations
        CreditService.allocate_subscription_credits(
            user=self.user,
            amount=100,
            subscription=self.subscription
        )
        
        # Create 3 expired reservations
        for i in range(3):
            CreditService.reserve_credits(
                user=self.user,
                amount=5,
                analysis_type=f'test-{i}',
                expires_at=timezone.now() - timedelta(minutes=10)
            )
        
        # Process expired reservations
        count = CreditService.process_expired_reservations()
        
        # Check that all were processed
        self.assertEqual(count, 3)
        
        # Check that all reservations are now expired
        self.assertEqual(
            CreditReservation.objects.filter(status='expired').count(),
            3
        )
    
    def test_reset_monthly_subscription_credits(self):
        # Add some usage to the balance
        CreditService.allocate_subscription_credits(
            user=self.user,
            amount=100,
            subscription=self.subscription
        )
        
        # Use some credits
        reservation = CreditService.reserve_credits(
            user=self.user,
            amount=40,
            analysis_type='resume'
        )
        
        CreditService.consume_reservation(reservation.id)
        
        # Reset monthly credits
        transaction = CreditService.reset_monthly_subscription_credits(self.subscription)
        
        # Refresh from database
        self.balance.refresh_from_db()
        
        # Check balance
        self.assertEqual(self.balance.subscription_credits_total, 100)  # Reset to plan amount
        self.assertEqual(self.balance.subscription_credits_used, 0)  # Reset to 0
        
        # Check transaction
        self.assertEqual(transaction.transaction_type, 'allocation')
        self.assertEqual(transaction.amount, 100)
    
    def test_adjust_credits(self):
        # Test manual credit adjustment
        transaction = CreditService.adjust_credits(
            user=self.user,
            amount=50,
            reason="Compensation for error"
        )
        
        # Refresh from database
        self.balance.refresh_from_db()
        
        # Check transaction
        self.assertEqual(transaction.transaction_type, 'adjustment')
        self.assertEqual(transaction.source, 'admin')
        self.assertEqual(transaction.amount, 50)
        
        # Check balance (purchased credits should increase)
        self.assertEqual(self.balance.purchased_credits_total, 50)