from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.db import transaction
from .models import CreditTransaction, CreditBalance, CreditReservation
from subscriptions.models import UserSubscription


@receiver(post_save, sender=UserSubscription)
def create_credit_balance(sender, instance, created, **kwargs):
    """
    Create a credit balance record when a new subscription is created.
    """
    if created:
        # Check if the credit balance already exists
        if not hasattr(instance, 'credit_balance'):
            # Create credit balance with subscription credits
            CreditBalance.objects.create(
                user=instance.user,
                subscription=instance,
                subscription_credits_total=instance.current_period_credits,
                subscription_credits_used=instance.current_period_credits_used,
                subscription_credits_reserved=0,
                purchased_credits_total=instance.purchased_credits,
                purchased_credits_used=instance.purchased_credits_used,
                purchased_credits_reserved=0
            )


@receiver(post_save, sender=CreditTransaction)
def update_credit_balance(sender, instance, created, **kwargs):
    """
    Update the credit balance when a transaction is created or updated.
    """
    if not created:
        # Only handle new transactions
        return
    
    with transaction.atomic():
        # Get or create the user's credit balance
        credit_balance, created = CreditBalance.objects.get_or_create(
            user=instance.user,
            defaults={
                'subscription': instance.subscription,
                'subscription_credits_total': 0,
                'subscription_credits_used': 0,
                'subscription_credits_reserved': 0,
                'purchased_credits_total': 0,
                'purchased_credits_used': 0,
                'purchased_credits_reserved': 0
            }
        )
        
        # Update the credit balance based on the transaction type
        if instance.transaction_type == 'allocation':
            # Adding credits
            if instance.credit_source == 'subscription':
                credit_balance.subscription_credits_total += instance.amount
            elif instance.credit_source == 'purchased':
                credit_balance.purchased_credits_total += instance.amount
        
        elif instance.transaction_type == 'reservation':
            # Reserving credits - use abs() since reservation amounts are stored as negative
            if instance.credit_source == 'subscription':
                credit_balance.subscription_credits_reserved += abs(instance.amount)
            elif instance.credit_source == 'purchased':
                credit_balance.purchased_credits_reserved += abs(instance.amount)
            elif instance.credit_source == 'mixed':
                # Details should contain the breakdown
                details = instance.details or {}
                subscription_amount = details.get('subscription_amount', 0)
                purchased_amount = details.get('purchased_amount', 0)
                
                # Ensure we're adding positive values to the reserved counts
                credit_balance.subscription_credits_reserved += abs(subscription_amount)
                credit_balance.purchased_credits_reserved += abs(purchased_amount)
        
        elif instance.transaction_type == 'consumption':
            # Consuming credits (converting reserved to used)
            if instance.credit_source == 'subscription':
                # For consumption, amount is positive but we need to decrease reserved
                credit_balance.subscription_credits_reserved -= abs(instance.amount)
                credit_balance.subscription_credits_used += abs(instance.amount)
            elif instance.credit_source == 'purchased':
                credit_balance.purchased_credits_reserved -= abs(instance.amount)
                credit_balance.purchased_credits_used += abs(instance.amount)
            elif instance.credit_source == 'mixed':
                # Details should contain the breakdown
                details = instance.details or {}
                subscription_amount = details.get('subscription_amount', 0)
                purchased_amount = details.get('purchased_amount', 0)
                
                # Ensure we're using positive values
                credit_balance.subscription_credits_reserved -= abs(subscription_amount)
                credit_balance.subscription_credits_used += abs(subscription_amount)
                
                credit_balance.purchased_credits_reserved -= abs(purchased_amount)
                credit_balance.purchased_credits_used += abs(purchased_amount)
        
        elif instance.transaction_type == 'refund':
            # Refunding credits (removing from reserved)
            if instance.credit_source == 'subscription':
                # For refunds, amount is positive and we're reducing the reserved amount
                credit_balance.subscription_credits_reserved -= abs(instance.amount)
            elif instance.credit_source == 'purchased':
                credit_balance.purchased_credits_reserved -= abs(instance.amount)
            elif instance.credit_source == 'mixed':
                # Details should contain the breakdown
                details = instance.details or {}
                subscription_amount = details.get('subscription_amount', 0)
                purchased_amount = details.get('purchased_amount', 0)
                
                # Ensure we're using positive values for subtraction
                credit_balance.subscription_credits_reserved -= abs(subscription_amount)
                credit_balance.purchased_credits_reserved -= abs(purchased_amount)
        
        elif instance.transaction_type == 'expiration':
            # Expiring credits (removing from total)
            if instance.credit_source == 'subscription':
                credit_balance.subscription_credits_total -= instance.amount
            elif instance.credit_source == 'purchased':
                credit_balance.purchased_credits_total -= instance.amount
        
        elif instance.transaction_type == 'adjustment':
            # Manual adjustment (could be positive or negative)
            if instance.credit_source == 'subscription':
                credit_balance.subscription_credits_total += instance.amount
            elif instance.credit_source == 'purchased':
                credit_balance.purchased_credits_total += instance.amount
        
        # Save the updated balance
        credit_balance.save()


@receiver(post_save, sender=CreditReservation)
def handle_reservation_status_change(sender, instance, **kwargs):
    """
    Update the credit balance when a reservation status changes.
    """
    # Only handle status changes, not new reservations
    if kwargs.get('created', False):
        return
    
    # Check if the status was changed to completed, refunded, or expired
    if instance.status in ['completed', 'refunded', 'expired', 'failed']:
        # Create a transaction to reflect the status change
        if instance.status == 'completed':
            # Create a consumption transaction
            transaction_type = 'consumption'
            description = f"Credits consumed for {instance.analysis_type} analysis"
        elif instance.status in ['refunded', 'expired', 'failed']:
            # Create a refund transaction
            transaction_type = 'refund'
            description = f"Credits refunded from {instance.analysis_type} analysis ({instance.status})"
        
        # Determine credit source
        if instance.subscription_credits > 0 and instance.purchased_credits > 0:
            credit_source = 'mixed'
            details = {
                'subscription_amount': instance.subscription_credits,
                'purchased_amount': instance.purchased_credits,
                'reservation_id': str(instance.id),
                'analysis_id': str(instance.analysis_id) if instance.analysis_id else None,
                'reason': instance.status
            }
        elif instance.subscription_credits > 0:
            credit_source = 'subscription'
            details = {
                'reservation_id': str(instance.id),
                'analysis_id': str(instance.analysis_id) if instance.analysis_id else None,
                'reason': instance.status
            }
        elif instance.purchased_credits > 0:
            credit_source = 'purchased'
            details = {
                'reservation_id': str(instance.id),
                'analysis_id': str(instance.analysis_id) if instance.analysis_id else None,
                'reason': instance.status
            }
        else:
            # No credits were reserved
            return
        
        # Create the transaction
        CreditTransaction.objects.create(
            user=instance.user,
            subscription=instance.subscription,
            transaction_type=transaction_type,
            credit_source=credit_source,
            amount=instance.total_credits,
            description=description,
            reference_id=instance.id,
            details=details
        )