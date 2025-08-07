from datetime import datetime, timedelta
from decimal import Decimal
from django.utils import timezone
from django.db import transaction
from django.db.models import F, Q
from django.conf import settings

from credits.models import CreditTransaction, CreditBalance, CreditReservation
from credits.locking import with_user_credit_lock


class CreditService:
    """
    Service class for handling credit operations.
    Provides methods for allocating, reserving, consuming, refunding, and expiring credits.
    """
    
    @staticmethod
    @transaction.atomic
    def allocate_subscription_credits(user, amount, subscription=None, description=None):
        """
        Allocate subscription credits to a user's balance.
        Called when a subscription is created or renewed monthly.
        
        Args:
            user: The user to allocate credits to
            amount: Number of credits to allocate
            subscription: Optional UserSubscription instance
            description: Optional description of the allocation
            
        Returns:
            CreditTransaction: The created transaction
        """
        # Create the credit transaction
        transaction = CreditTransaction.objects.create(
            user=user,
            transaction_type='allocation',
            credit_source='subscription',
            amount=amount,
            subscription=subscription,
            description=description or f"Monthly subscription credit allocation of {amount} credits"
        )
        
        # CreditBalance will be updated via signals
        return transaction
    
    @staticmethod
    @transaction.atomic
    def allocate_purchased_credits(user, amount, purchase=None, description=None):
        """
        Allocate purchased credits to a user's balance.
        Called when a credit package is purchased.
        
        Args:
            user: The user to allocate credits to
            amount: Number of credits to allocate
            purchase: Optional CreditPurchase instance
            description: Optional description of the allocation
            
        Returns:
            CreditTransaction: The created transaction
        """
        # Create the credit transaction
        transaction = CreditTransaction.objects.create(
            user=user,
            transaction_type='allocation',
            credit_source='purchased',
            amount=amount,
            description=description or f"Purchase of {amount} credits",
            reference_id=purchase.id if purchase else None
        )
        
        # CreditBalance will be updated via signals
        return transaction
    
    @staticmethod
    @with_user_credit_lock(timeout=10, max_retries=5)  # Apply locking to prevent race conditions
    def reserve_credits(user=None, amount=None, analysis_type=None, analysis_id=None, 
                       expires_at=None, reservation_id=None):
        """
        Reserve credits for an upcoming operation or update an existing reservation.
        
        Args:
            user: The user reserving credits (required for new reservations)
            amount: Number of credits to reserve (required for new reservations)
            analysis_type: Type of analysis being performed (required for new reservations)
            analysis_id: Optional ID of the analysis
            expires_at: Optional expiration time for the reservation
            reservation_id: ID of an existing reservation to update (for updating only)
            
        Returns:
            CreditReservation: The created or updated reservation
            
        Raises:
            ValueError: If user doesn't have enough credits or reservation not found
        """
        # Check if we're updating an existing reservation
        if reservation_id:
            try:
                reservation = CreditReservation.objects.get(id=reservation_id, status='active')
                
                # Update the analysis_id if provided
                if analysis_id:
                    reservation.analysis_id = analysis_id
                    reservation.save(update_fields=['analysis_id'])
                
                return reservation
                
            except CreditReservation.DoesNotExist:
                raise ValueError(f"No active reservation found with ID {reservation_id}")
        
        # We're creating a new reservation
        if not user or not amount or not analysis_type:
            raise ValueError("User, amount, and analysis_type are required for creating a new reservation")
            
        from .utils import check_credit_requirements
        
        # Check if user has enough credits and get credit breakdown
        has_enough, required_credits, available_credits, credit_breakdown = check_credit_requirements(
            user=user,
            analysis_type=analysis_type
        )
        
        if not has_enough:
            raise ValueError(f"Insufficient credits. User has {available_credits}, needs {required_credits}")
        
        # Get subscription info for tracking
        try:
            subscription = user.subscription
        except:
            subscription = None
            
        # Extract credit amounts to use
        subscription_credits = credit_breakdown['subscription_credits']
        purchased_credits = credit_breakdown['purchased_credits']
        
        # Determine reservation expiration (default 30 minutes)
        if expires_at is None:
            # Get from settings or use default
            expiry_minutes = getattr(settings, 'CREDIT_SETTINGS', {}).get('RESERVATION_EXPIRY_MINUTES', 30)
            expires_at = timezone.now() + timedelta(minutes=expiry_minutes)
            
        # Create the reservation
        reservation = CreditReservation.objects.create(
            user=user,
            subscription=subscription,
            analysis_type=analysis_type,
            analysis_id=analysis_id,
            subscription_credits=subscription_credits,
            purchased_credits=purchased_credits,
            total_credits=amount,
            status='active',
            expires_at=expires_at
        )
        
        # Determine transaction source based on credit usage
        if subscription_credits > 0 and purchased_credits > 0:
            source = 'mixed'
            details = {
                'subscription_amount': subscription_credits,
                'purchased_amount': purchased_credits
            }
        elif subscription_credits > 0:
            source = 'subscription'
            details = None
        else:
            source = 'purchased'
            details = None
        
        # Then create the transaction
        transaction = CreditTransaction.objects.create(
            user=user,
            subscription=subscription,
            transaction_type='reservation',
            credit_source=source,
            amount=-amount,  # Negative amount to decrease available credits
            description=f"Credit reservation for {analysis_type}",
            details=details,
            reference_id=reservation.id
        )
        
        # Link the transaction to the reservation
        reservation.transaction = transaction
        reservation.save(update_fields=['transaction'])
        
        return reservation
    
    @staticmethod
    @with_user_credit_lock(timeout=10, max_retries=5)
    def consume_reservation(reservation_id, analysis_id=None, description=None):
        """
        Mark reserved credits as consumed (analysis completed successfully).
        
        Args:
            reservation_id: ID of the reservation to consume
            analysis_id: Optional ID of the completed analysis
            description: Optional description
            
        Returns:
            CreditTransaction: The created transaction
            
        Raises:
            ValueError: If reservation doesn't exist or isn't in active status
        """
        try:
            reservation = CreditReservation.objects.get(id=reservation_id, status='active')
        except CreditReservation.DoesNotExist:
            raise ValueError(f"No active reservation found with ID {reservation_id}")
        
        # Update reservation
        reservation.status = 'completed'
        if analysis_id:
            reservation.analysis_id = analysis_id
        reservation.completed_at = timezone.now()
        reservation.save()
        
        # Create consumption transaction (zero-sum as credits already deducted during reservation)
        transaction = CreditTransaction.objects.create(
            user=reservation.user,
            transaction_type='consumption',
            credit_source='mixed',  # Using 'mixed' as a fallback for analysis operations
            amount=0,  # Zero-sum transaction since credits were already deducted
            description=description or f"Credits consumed for {reservation.analysis_type}",
            reference_id=reservation.id
        )
        
        return transaction
    
    @staticmethod
    @with_user_credit_lock(timeout=10, max_retries=5)
    def refund_reservation(reservation_id, reason=None):
        """
        Refund credits from a reservation back to the user's balance.
        
        Args:
            reservation_id: ID of the reservation to refund
            reason: Optional reason for the refund
            
        Returns:
            CreditTransaction: The created transaction or None if reservation not found
            
        Raises:
            ValueError: If reservation doesn't exist or isn't in active status
        """
        # Add extra safeguards around reservation retrieval
        try:
            # Check if reservation exists
            try:
                reservation = CreditReservation.objects.get(id=reservation_id)
            except CreditReservation.DoesNotExist:
                # Log the missing reservation but don't raise an exception - this
                # could happen in error handling paths when the reservation wasn't created
                import logging
                logger = logging.getLogger(__name__)
                logger.warning(f"Attempted to refund non-existent reservation with ID {reservation_id}")
                return None
                
            # Check if reservation is in a state that can be refunded
            if reservation.status != 'active':
                # If it's already refunded or completed, just return
                if reservation.status in ['refunded', 'completed', 'expired']:
                    return None
                    
            # Update reservation
            reservation.status = 'refunded'
            reservation.completed_at = timezone.now()
            reservation.save()
            
            # Create refund transaction
            transaction = CreditTransaction.objects.create(
                user=reservation.user,
                transaction_type='refund',
                credit_source='mixed',  # Using 'mixed' as a fallback for analysis operations
                amount=abs(reservation.total_credits),  # Use positive amount with abs() to be safe
                description=reason or f"Refund of reservation for {reservation.analysis_type}",
                reference_id=reservation.id
            )
            
            return transaction
            
        except Exception as e:
            # Log any errors but don't let them propagate to avoid breaking error handling paths
            import logging
            logger = logging.getLogger(__name__)
            logger.error(f"Error refunding reservation {reservation_id}: {str(e)}", exc_info=True)
            return None
    
    @staticmethod
    @transaction.atomic
    def expire_reservation(reservation_id):
        """
        Mark a reservation as expired and refund the credits.
        
        Args:
            reservation_id: ID of the reservation to expire
            
        Returns:
            CreditTransaction: The created transaction
            
        Raises:
            ValueError: If reservation doesn't exist or isn't in active status
        """
        try:
            reservation = CreditReservation.objects.get(id=reservation_id, status='active')
        except CreditReservation.DoesNotExist:
            raise ValueError(f"No active reservation found with ID {reservation_id}")
        
        # Update reservation
        reservation.status = 'expired'
        reservation.completed_at = timezone.now()
        reservation.save()
        
        # Create refund transaction
        transaction = CreditTransaction.objects.create(
            user=reservation.user,
            transaction_type='refund',
            credit_source='mixed',  # Using 'mixed' as a fallback for expired reservations
            amount=reservation.total_credits,  # Positive amount to increase available credits
            description=f"Automatic refund of expired reservation for {reservation.analysis_type}",
            reference_id=reservation.id
        )
        
        return transaction
    
    @staticmethod
    @transaction.atomic
    def adjust_credits(user, amount, reason, admin_user=None):
        """
        Manually adjust a user's credit balance (admin operation).
        
        Args:
            user: The user to adjust credits for
            amount: Amount to adjust (positive or negative)
            reason: Reason for adjustment
            admin_user: The admin performing the adjustment
            
        Returns:
            CreditTransaction: The created transaction
        """
        admin_info = f" by {admin_user.email}" if admin_user else ""
        
        # Create adjustment transaction
        transaction = CreditTransaction.objects.create(
            user=user,
            transaction_type='adjustment',
            credit_source='mixed',  # Using 'mixed' as a fallback for admin adjustments
            amount=amount,
            description=f"Manual adjustment{admin_info}: {reason}"
        )
        
        return transaction
    
    @classmethod
    def process_expired_reservations(cls):
        """
        Process all expired reservations and refund credits.
        This method should be called by a scheduled task.
        
        Returns:
            int: Number of expired reservations processed
        """
        now = timezone.now()
        expired_reservations = CreditReservation.objects.filter(
            status='active',
            expires_at__lt=now
        )
        
        count = 0
        for reservation in expired_reservations:
            cls.expire_reservation(reservation.id)
            count += 1
            
        return count
    
    @classmethod
    @with_user_credit_lock(timeout=15, max_retries=5)  # Longer timeout for this operation
    def reset_monthly_subscription_credits(cls, subscription):
        """
        Reset monthly subscription credits for a user.
        This should be called when a subscription renews.
        
        Args:
            subscription: The UserSubscription to reset credits for
            
        Returns:
            CreditTransaction: The created transaction
        """
        user = subscription.user
        plan = subscription.plan
        
        # Get credit balance
        try:
            balance = CreditBalance.objects.get(user=user)
        except CreditBalance.DoesNotExist:
            # Create balance if it doesn't exist (shouldn't happen normally)
            balance = CreditBalance.objects.create(user=user)
        
        # Expire any leftover subscription credits
        leftover_credits = balance.subscription_credits_total - balance.subscription_credits_used
        if leftover_credits > 0:
            # Create expiration transaction
            CreditTransaction.objects.create(
                user=user,
                transaction_type='expiration',
                credit_source='subscription',
                amount=-leftover_credits,
                subscription=subscription,
                description=f"Expiration of {leftover_credits} unused subscription credits from previous period"
            )
        
        # Reset the subscription credits in the balance
        balance.subscription_credits_total = plan.included_credits
        balance.subscription_credits_used = 0
        balance.save()
        
        # Allocate the new credits
        return cls.allocate_subscription_credits(
            user=user,
            amount=plan.included_credits,
            subscription=subscription,
            description=f"Monthly reset: {plan.included_credits} credits allocated for {plan.name} plan"
        )