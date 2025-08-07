from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from django.db import transaction
from subscriptions.models import SubscriptionPlan, UserSubscription
# Use direct subscription creation instead of service to avoid namespace conflicts
from user_accounts.models import UserProfile
import uuid
from datetime import datetime, timedelta
from django.utils import timezone

User = get_user_model()

class Command(BaseCommand):
    help = 'Upgrade a specific user to Premium subscription with proper profile type update'

    def add_arguments(self, parser):
        parser.add_argument(
            '--email',
            type=str,
            required=True,
            help='Email of the user to upgrade to Premium'
        )
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Preview changes without applying them'
        )

    def handle(self, *args, **options):
        email = options['email']
        dry_run = options['dry_run']
        
        self.stdout.write(f"Starting Premium upgrade process for user: {email}")
        
        try:
            # Get the user
            user = User.objects.get(email=email)
            self.stdout.write(f"User found: {user.email} (ID: {user.id})")
            
            # Check current profile
            if hasattr(user, 'profile') and user.profile:
                current_profile_type = user.profile.profile_type
                self.stdout.write(f"Current profile type: {current_profile_type}")
            else:
                self.stdout.write("No profile found - will be created during subscription process")
            
            # Check current subscription
            current_subscription = UserSubscription.objects.filter(
                user=user, 
                status__in=['active', 'trialing', 'past_due']
            ).first()
            
            if current_subscription:
                self.stdout.write(f"Current subscription: {current_subscription.plan.name}")
                if current_subscription.plan.plan_type == 'Premium':
                    self.stdout.write("User already has Premium subscription")
                    return
            
            # Get Premium plan
            premium_plan = SubscriptionPlan.objects.get(plan_type='Premium')
            self.stdout.write(f"Premium plan found: {premium_plan.name}")
            
            if dry_run:
                self.stdout.write("\nDRY RUN - Changes that would be made:")
                self.stdout.write(f"   - Create subscription to: {premium_plan.name}")
                self.stdout.write(f"   - Update profile_type to: Premium")
                self.stdout.write(f"   - Set monthly credits to: {premium_plan.monthly_credits}")
                self.stdout.write("   - Enable both candidate and employer analysis access")
                return
            
            # Create subscription using the proper service
            with transaction.atomic():
                self.stdout.write("Creating Premium subscription...")
                
                # Ensure user has a profile
                if not hasattr(user, 'profile') or not user.profile:
                    self.stdout.write("Creating user profile...")
                    UserProfile.objects.create(
                        user=user,
                        full_name=user.email.split('@')[0],  # Default name
                        profile_type='Premium'  # Will be updated by subscription service
                    )
                
                # Update existing subscription or create new one
                if current_subscription:
                    self.stdout.write(f"Updating existing subscription to Premium...")
                    subscription = current_subscription
                    subscription.plan = premium_plan
                    subscription.status = 'Active'
                    subscription.current_period_credits = premium_plan.monthly_credits
                    subscription.current_period_credits_used = 0
                    subscription.current_period_start = timezone.now()
                    subscription.current_period_end = timezone.now() + timezone.timedelta(days=30)
                    subscription.save()
                else:
                    self.stdout.write(f"Creating new Premium subscription...")
                    # Check if user has any subscription at all (including inactive ones)
                    any_subscription = UserSubscription.objects.filter(user=user).first()
                    
                    if any_subscription:
                        # User has an inactive subscription, update it instead
                        self.stdout.write("Found inactive subscription, updating...")
                        subscription = any_subscription
                        subscription.plan = premium_plan
                        subscription.status = 'Active'
                        subscription.current_period_credits = premium_plan.monthly_credits
                        subscription.current_period_credits_used = 0
                        subscription.current_period_start = timezone.now()
                        subscription.current_period_end = timezone.now() + timezone.timedelta(days=30)
                        subscription.save()
                    else:
                        # No subscription exists at all
                        current_period_end = timezone.now() + timezone.timedelta(days=30)
                        
                        subscription = UserSubscription.objects.create(
                            user=user,
                            plan=premium_plan,
                            status='Active',
                            current_period_credits=premium_plan.monthly_credits,
                            current_period_credits_used=0,
                            purchased_credits=0,
                            purchased_credits_used=0,
                            start_date=timezone.now(),
                            current_period_start=timezone.now(),
                            current_period_end=current_period_end
                        )
                
                # Update the user's profile type to match the subscription plan type
                if user.profile.profile_type != premium_plan.plan_type:
                    user.profile.profile_type = premium_plan.plan_type
                    user.profile.save()
                
                # Update the user's subscription status
                user.subscription_status = 'Active'
                user.save()
                
                self.stdout.write("Premium upgrade completed successfully!")
                self.stdout.write(f"   - Subscription ID: {subscription.id}")
                self.stdout.write(f"   - Profile type updated to: {user.profile.profile_type}")
                self.stdout.write(f"   - Monthly credits: {premium_plan.monthly_credits}")
                self.stdout.write(f"   - User.profile_type property returns: {user.profile_type}")
                
        except User.DoesNotExist:
            self.stdout.write(self.style.ERROR(f"ERROR: User with email '{email}' not found"))
        except SubscriptionPlan.DoesNotExist:
            self.stdout.write(self.style.ERROR("ERROR: Premium plan not found in database"))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"ERROR: Error during upgrade: {str(e)}"))
            raise