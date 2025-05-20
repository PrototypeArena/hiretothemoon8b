from django.core.management.base import BaseCommand
from django.utils import timezone
from django.db import transaction

from subscriptions.models import UserSubscription
from credits.services import CreditService


class Command(BaseCommand):
    help = 'Reset monthly subscription credits for active subscriptions'

    def add_arguments(self, parser):
        parser.add_argument(
            '--subscription-id',
            type=int,
            help='Reset credits for a specific subscription ID only',
        )
        parser.add_argument(
            '--user-id',
            type=int,
            help='Reset credits for a specific user ID only',
        )
        parser.add_argument(
            '--force',
            action='store_true',
            help='Force reset even if not due for renewal',
        )

    def handle(self, *args, **options):
        self.stdout.write(self.style.HTTP_INFO('Starting monthly credit reset process...'))
        
        # Filter subscriptions based on command line arguments
        subscriptions_query = UserSubscription.objects.filter(status='active')
        
        if options['subscription_id']:
            subscriptions_query = subscriptions_query.filter(id=options['subscription_id'])
            self.stdout.write(f"Filtering for subscription ID: {options['subscription_id']}")
            
        if options['user_id']:
            subscriptions_query = subscriptions_query.filter(user_id=options['user_id'])
            self.stdout.write(f"Filtering for user ID: {options['user_id']}")
        
        if not options['force']:
            # Only process subscriptions that are due for reset (last reset > 30 days ago)
            thirty_days_ago = timezone.now() - timezone.timedelta(days=30)
            subscriptions_query = subscriptions_query.filter(
                last_renewed_at__lt=thirty_days_ago
            )
        
        subscription_count = subscriptions_query.count()
        self.stdout.write(f"Found {subscription_count} subscriptions to process")
        
        if subscription_count == 0:
            self.stdout.write(self.style.SUCCESS('No subscriptions need credit reset.'))
            return
        
        processed_count = 0
        error_count = 0
        
        for subscription in subscriptions_query:
            try:
                with transaction.atomic():
                    self.stdout.write(f"Processing subscription {subscription.id} for user {subscription.user.email}")
                    
                    # Reset subscription credits
                    CreditService.reset_monthly_subscription_credits(subscription)
                    
                    # Update last_renewed_at date
                    subscription.last_renewed_at = timezone.now()
                    subscription.save(update_fields=['last_renewed_at'])
                    
                    processed_count += 1
            except Exception as e:
                error_count += 1
                self.stdout.write(
                    self.style.ERROR(
                        f"Error processing subscription {subscription.id}: {str(e)}"
                    )
                )
        
        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully reset credits for {processed_count} subscriptions '
                f'({error_count} errors)'
            )
        )