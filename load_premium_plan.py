#!/usr/bin/env python3
"""
Load the Premium subscription plan directly into the database.
This script handles the case where some plans exist but Premium is missing.
"""

import os
import sys
import django
from decimal import Decimal
from datetime import datetime

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hire_to_the_moon.settings')
django.setup()

from subscriptions.models import SubscriptionPlan
from django.db import transaction
from django.utils import timezone

def load_premium_plan():
    """Load the Premium subscription plan into the database."""
    print("🌟 Loading Premium subscription plan...")
    
    try:
        # Check if Premium plan already exists
        if SubscriptionPlan.objects.filter(plan_type='Premium').exists():
            print("✅ Premium plan already exists in database")
            return True
        
        # Premium plan data from fixture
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
            print("📝 Creating Premium plan...")
            premium_plan = SubscriptionPlan.objects.create(**premium_plan_data)
            print(f"✅ Premium plan created successfully!")
            print(f"   - ID: {premium_plan.id}")
            print(f"   - Name: {premium_plan.name}")
            print(f"   - Type: {premium_plan.plan_type}")
            print(f"   - Price: ${premium_plan.price}/month")
            print(f"   - Credits: {premium_plan.monthly_credits}/month")
            
        return True
        
    except Exception as e:
        print(f"❌ Error loading Premium plan: {e}")
        return False

def verify_premium_plan():
    """Verify the Premium plan was loaded correctly."""
    print("\n🔍 Verifying Premium plan...")
    
    try:
        premium_plan = SubscriptionPlan.objects.get(plan_type='Premium')
        print("✅ Premium plan verification successful:")
        print(f"   - Name: {premium_plan.name}")
        print(f"   - Can access candidate analysis: {premium_plan.can_access_candidate_analysis}")
        print(f"   - Can access employer analysis: {premium_plan.can_access_employer_analysis}")
        print(f"   - Can purchase additional credits: {premium_plan.can_purchase_additional_credits}")
        return True
        
    except SubscriptionPlan.DoesNotExist:
        print("❌ Premium plan not found after creation")
        return False
    except Exception as e:
        print(f"❌ Error verifying Premium plan: {e}")
        return False

if __name__ == '__main__':
    success = load_premium_plan()
    if success:
        verify_premium_plan()
    
    sys.exit(0 if success else 1)