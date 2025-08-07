#!/usr/bin/env python3
"""
Check existing subscription plans in the database.
"""

import os
import sys
import django

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hire_to_the_moon.settings')
django.setup()

from subscriptions.models import SubscriptionPlan

def check_existing_plans():
    """Check what subscription plans exist in the database."""
    print("🔍 Checking existing subscription plans...")
    
    try:
        plans = SubscriptionPlan.objects.all()
        total_count = plans.count()
        
        print(f"📊 Total subscription plans in database: {total_count}")
        
        if total_count == 0:
            print("✅ No existing plans - safe to load fixtures")
            return True
        
        print("\n📋 Existing plans:")
        for plan in plans:
            print(f"   - {plan.name} ({plan.plan_type})")
        
        # Check if Premium plan exists
        premium_exists = plans.filter(plan_type='Premium').exists()
        print(f"\n🌟 Premium plan exists: {premium_exists}")
        
        if not premium_exists:
            print("⚠️  Premium plan missing - need to load it")
        
        return not premium_exists  # Return True if Premium is missing
        
    except Exception as e:
        print(f"❌ Error checking plans: {e}")
        return False

if __name__ == '__main__':
    check_existing_plans()