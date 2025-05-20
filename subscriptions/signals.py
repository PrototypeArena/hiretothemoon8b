from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from .models import UserSubscription, SubscriptionHistory, CreditPurchase
from django.utils import timezone


@receiver(post_save, sender=UserSubscription)
def log_subscription_changes(sender, instance, created, **kwargs):
    """
    Signal handler to log subscription changes in the history.
    """
    if created:
        # Log subscription creation
        SubscriptionHistory.objects.create(
            user=instance.user,
            subscription=instance,
            action='created',
            to_plan=instance.plan,
            to_status=instance.status,
            credits_affected=instance.current_period_credits,
            details={
                'subscription_id': str(instance.id),
                'plan_name': instance.plan.name,
                'monthly_credits': instance.current_period_credits
            }
        )
    else:
        # Check if this is a save triggered by our own signal handling
        # to avoid infinite recursion
        if hasattr(instance, '_skip_history_log') and instance._skip_history_log:
            return
        
        # Get the previous state of the subscription
        try:
            old_instance = UserSubscription.objects.get(id=instance.id)
            
            # Check for plan change
            if old_instance.plan != instance.plan:
                SubscriptionHistory.objects.create(
                    user=instance.user,
                    subscription=instance,
                    action='changed',
                    from_plan=old_instance.plan,
                    to_plan=instance.plan,
                    credits_affected=instance.current_period_credits - old_instance.current_period_credits,
                    details={
                        'subscription_id': str(instance.id),
                        'old_plan_name': old_instance.plan.name,
                        'new_plan_name': instance.plan.name,
                        'old_monthly_credits': old_instance.current_period_credits,
                        'new_monthly_credits': instance.current_period_credits
                    }
                )
            
            # Check for status change
            if old_instance.status != instance.status:
                action = 'status_changed'
                if instance.status == 'Canceled':
                    action = 'canceled'
                elif old_instance.status == 'Canceled' and instance.status == 'Active':
                    action = 'reactivated'
                
                SubscriptionHistory.objects.create(
                    user=instance.user,
                    subscription=instance,
                    action=action,
                    from_status=old_instance.status,
                    to_status=instance.status,
                    details={
                        'subscription_id': str(instance.id),
                        'plan_name': instance.plan.name
                    }
                )
            
            # Check for credit changes (monthly reset)
            if (old_instance.current_period_credits != instance.current_period_credits and
                old_instance.current_period_credits_used == instance.current_period_credits_used):
                SubscriptionHistory.objects.create(
                    user=instance.user,
                    subscription=instance,
                    action='credits_reset',
                    credits_affected=instance.current_period_credits - old_instance.current_period_credits,
                    details={
                        'subscription_id': str(instance.id),
                        'plan_name': instance.plan.name,
                        'old_credits': old_instance.current_period_credits,
                        'new_credits': instance.current_period_credits
                    }
                )
        except UserSubscription.DoesNotExist:
            # This shouldn't happen, but just in case
            pass


@receiver(post_save, sender=CreditPurchase)
def process_completed_purchase(sender, instance, created, **kwargs):
    """
    Signal handler to process completed credit purchases.
    Adds credits to the user's subscription when a purchase is completed.
    """
    if not created and instance.status == 'completed' and instance.completed_at:
        try:
            # Get the user's subscription
            subscription = UserSubscription.objects.get(user=instance.user)
            
            # Add purchased credits to the user's subscription
            subscription.purchased_credits += instance.credits
            
            # Skip history logging for this update
            subscription._skip_history_log = True
            subscription.save()
            
            # Create a history record for adding credits
            SubscriptionHistory.objects.create(
                user=instance.user,
                subscription=subscription,
                action='credits_added',
                credits_affected=instance.credits,
                details={
                    'purchase_id': str(instance.id),
                    'package_name': instance.package.name,
                    'amount_paid': str(instance.amount_paid),
                    'credits_added': instance.credits
                }
            )
        except UserSubscription.DoesNotExist:
            # User doesn't have a subscription, can't add credits
            pass