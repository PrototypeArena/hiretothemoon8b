#!/usr/bin/env python3
"""
Direct script to upgrade a user to Premium subscription.
This script can be run independently of Django management commands.

Usage:
    python upgrade_user_to_premium.py --email feedback@prototypearena.ai
    python upgrade_user_to_premium.py --email feedback@prototypearena.ai --dry-run
"""

import os
import sys
import django
from datetime import datetime, timedelta
import argparse

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hire_to_the_moon.settings')
django.setup()

from django.contrib.auth import get_user_model
from django.db import transaction
from django.utils import timezone
from subscriptions.models import SubscriptionPlan, UserSubscription
# Import specific functions from subscriptions.services.py by adding it to __init__.py
# For now, we'll replicate the create_subscription logic directly
from subscriptions.models import UserSubscription
from user_accounts.models import UserProfile

User = get_user_model()

def upgrade_user_to_premium(email, dry_run=False):
    """
    Upgrade a user to Premium subscription with proper profile type update.
    
    Args:
        email (str): Email of the user to upgrade
        dry_run (bool): If True, show what would be done without making changes
    """
    print(f"Starting Premium upgrade process for user: {email}")
    
    try:
        # Get the user
        user = User.objects.get(email=email)
        print(f"User found: {user.email} (ID: {user.id})")
        
        # Check current profile
        if hasattr(user, 'profile') and user.profile:
            current_profile_type = user.profile.profile_type
            print(f"Current profile type: {current_profile_type}")
        else:
            print("No profile found - will be created during subscription process")
        
        # Check current subscription
        current_subscription = UserSubscription.objects.filter(
            user=user, 
            status__in=['active', 'trialing', 'past_due']
        ).first()
        
        if current_subscription:
            print(f"Current subscription: {current_subscription.plan.name}")
            if current_subscription.plan.plan_type == 'Premium':
                print("User already has Premium subscription")
                return True
        
        # Get Premium plan
        premium_plan = SubscriptionPlan.objects.get(plan_type='Premium')
        print(f"Premium plan found: {premium_plan.name}")
        
        if dry_run:
            print("\nDRY RUN - Changes that would be made:")
            print(f"   - Create subscription to: {premium_plan.name}")
            print(f"   - Update profile_type to: Premium")
            print(f"   - Set monthly credits to: {premium_plan.monthly_credits}")
            print("   - Enable both candidate and employer analysis access")
            return True
        
        # Create subscription using proper approach
        with transaction.atomic():
            print("Creating Premium subscription...")
            
            # Ensure user has a profile
            if not hasattr(user, 'profile') or not user.profile:
                print("Creating user profile...")
                UserProfile.objects.create(
                    user=user,
                    full_name=user.email.split('@')[0],  # Default name
                    profile_type='Premium'
                )
            
            # Update existing subscription or create new one
            if current_subscription:
                print(f"Updating existing subscription to Premium...")
                subscription = current_subscription
                subscription.plan = premium_plan
                subscription.status = 'Active'
                subscription.current_period_credits = premium_plan.monthly_credits
                subscription.current_period_credits_used = 0
                # Reset period to start fresh
                subscription.current_period_start = timezone.now()
                subscription.current_period_end = timezone.now() + timezone.timedelta(days=30)
                subscription.save()
            else:
                print(f"Creating new Premium subscription...")
                # Check if user has any subscription at all (including inactive ones)
                any_subscription = UserSubscription.objects.filter(user=user).first()
                
                if any_subscription:
                    # User has an inactive subscription, update it instead
                    print("Found inactive subscription, updating...")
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
                    # Calculate the end of the current period (1 month from now)
                    current_period_end = timezone.now() + timezone.timedelta(days=30)
                    
                    # Create the subscription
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
            
            print("Premium upgrade completed successfully!")
            print(f"   - Subscription ID: {subscription.id}")
            print(f"   - Profile type updated to: {user.profile.profile_type}")
            print(f"   - Monthly credits: {premium_plan.monthly_credits}")
            print(f"   - User.profile_type property returns: {user.profile_type}")
            
            return True
            
    except User.DoesNotExist:
        print(f"ERROR: User with email '{email}' not found")
        return False
    except SubscriptionPlan.DoesNotExist:
        print("ERROR: Premium plan not found in database")
        return False
    except Exception as e:
        print(f"ERROR: Error during upgrade: {str(e)}")
        return False

def main():
    parser = argparse.ArgumentParser(description='Upgrade user to Premium subscription')
    parser.add_argument('--email', required=True, help='Email of the user to upgrade')
    parser.add_argument('--dry-run', action='store_true', help='Preview changes without applying them')
    
    args = parser.parse_args()
    
    success = upgrade_user_to_premium(args.email, args.dry_run)
    sys.exit(0 if success else 1)

if __name__ == '__main__':
    main()