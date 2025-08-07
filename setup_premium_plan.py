#!/usr/bin/env python3
"""
Comprehensive script to ensure Premium subscription plan is loaded.
Handles various scenarios: no plans, partial plans, or all plans exist.

python upgrade_user_to_premium.py --email feedback@prototypearena.ai
"""

import os
import sys
import django
from django.core.management import call_command

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hire_to_the_moon.settings')
django.setup()

from subscriptions.models import SubscriptionPlan
from django.db import transaction

def check_and_load_premium_plan():
    """
    Check if Premium plan exists and load it if missing.
    Uses the most appropriate method based on current database state.
    """
    print("🔍 Checking subscription plans in database...")
    
    try:
        # Check current state
        total_plans = SubscriptionPlan.objects.count()
        premium_exists = SubscriptionPlan.objects.filter(plan_type='Premium').exists()
        
        print(f"📊 Current state:")
        print(f"   - Total plans: {total_plans}")
        print(f"   - Premium exists: {premium_exists}")
        
        if premium_exists:
            print("✅ Premium plan already exists!")
            return True
        
        if total_plans == 0:
            print("📦 No plans exist - loading all plans from fixtures...")
            return load_all_plans()
        else:
            print("📝 Some plans exist but Premium missing - loading Premium only...")
            return load_premium_only()
            
    except Exception as e:
        print(f"❌ Error checking plans: {e}")
        return False

def load_all_plans():
    """Load all subscription plans from fixture."""
    try:
        print("🔄 Loading all subscription plans from fixture...")
        call_command('loaddata', 'subscription_plans.json', app_label='subscriptions')
        
        # Verify loading
        total_plans = SubscriptionPlan.objects.count()
        premium_exists = SubscriptionPlan.objects.filter(plan_type='Premium').exists()
        
        print(f"✅ Fixture loaded successfully!")
        print(f"   - Total plans: {total_plans}")
        print(f"   - Premium exists: {premium_exists}")
        
        return premium_exists
        
    except Exception as e:
        print(f"❌ Error loading fixture: {e}")
        return False

def load_premium_only():
    """Load only the Premium plan directly."""
    from decimal import Decimal
    from django.utils import timezone
    
    try:
        print("📝 Creating Premium plan directly...")
        
        premium_plan_data = {
            'id': 'f3b1c7e9-d4a2-4e8b-b6c5-7d9f8e5a4b3c',
            'name': 'Premium Plan',
            'plan_type': 'Premium',
            'description': 'Our most comprehensive plan with access to both candidate and employer analysis perspectives. Includes 40 monthly credits and the ability to purchase additional credits as needed.',
            'price': Decimal('29.99'),
            'currency': 'USD',
            'billing_cycle': 'monthly',
            'monthly_credits': 40,
            'can_access_candidate_analysis': True,
            'can_access_employer_analysis': True,
            'can_purchase_additional_credits': True,
            'stripe_product_id': 'prod_SKto3Si1NPERJF',
            'stripe_price_id': 'price_1RQE0eA08iqoQRiB6uP7o9Q4',
            'is_active': True,
            'created_at': timezone.now(),
            'updated_at': timezone.now()
        }
        
        with transaction.atomic():
            premium_plan = SubscriptionPlan.objects.create(**premium_plan_data)
            print(f"✅ Premium plan created successfully!")
            print(f"   - ID: {premium_plan.id}")
            print(f"   - Name: {premium_plan.name}")
            print(f"   - Type: {premium_plan.plan_type}")
            
        return True
        
    except Exception as e:
        print(f"❌ Error creating Premium plan: {e}")
        return False

def verify_premium_plan():
    """Verify Premium plan details."""
    try:
        premium = SubscriptionPlan.objects.get(plan_type='Premium')
        print("\n🌟 Premium Plan Details:")
        print(f"   - Name: {premium.name}")
        print(f"   - Price: ${premium.price}/month")
        print(f"   - Monthly Credits: {premium.monthly_credits}")
        print(f"   - Candidate Analysis: {premium.can_access_candidate_analysis}")
        print(f"   - Employer Analysis: {premium.can_access_employer_analysis}")
        print(f"   - Additional Credits: {premium.can_purchase_additional_credits}")
        print(f"   - Active: {premium.is_active}")
        return True
    except SubscriptionPlan.DoesNotExist:
        print("❌ Premium plan verification failed - not found")
        return False

if __name__ == '__main__':
    print("🚀 Premium Plan Setup Script")
    print("=" * 50)
    
    success = check_and_load_premium_plan()
    
    if success:
        verify_premium_plan()
        print("\n✅ Premium plan setup completed successfully!")
    else:
        print("\n❌ Premium plan setup failed!")
    
    sys.exit(0 if success else 1)