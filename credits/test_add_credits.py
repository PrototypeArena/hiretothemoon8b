"""
Test script to add credits to a user account.
Run this script with Django's shell_plus:

python manage.py shell_plus < credits/test_add_credits.py

This will add 500 credits to the test account feedback@prototypearena.ai.
"""

from django.contrib.auth import get_user_model
from credits.services import CreditService
from django.db import transaction

User = get_user_model()

# Configuration
USER_EMAIL = 'feedback@prototypearena.ai'
CREDIT_AMOUNT = 500
REASON = 'Test account credits for feature testing'

@transaction.atomic
def add_credits_to_user():
    # Find the user
    try:
        user = User.objects.get(email=USER_EMAIL)
    except User.DoesNotExist:
        print(f"ERROR: User with email {USER_EMAIL} does not exist")
        return
    
    # Get current credit balance
    try:
        from credits.models import CreditBalance
        balance_before = CreditBalance.objects.get(user=user)
        print(f"Before: User {USER_EMAIL} has {balance_before.total_available_credits} credits")
    except CreditBalance.DoesNotExist:
        print(f"Before: User {USER_EMAIL} has no credit balance record")
        balance_before = None
    
    # Add credits
    try:
        transaction = CreditService.adjust_credits(
            user=user,
            amount=CREDIT_AMOUNT,
            reason=REASON,
            admin_user=None
        )
        
        print(f"SUCCESS: Added {CREDIT_AMOUNT} credits to {USER_EMAIL}")
        print(f"Transaction ID: {transaction.id}")
        
        # Check new balance
        if balance_before:
            balance_after = CreditBalance.objects.get(user=user)
            print(f"After: User {USER_EMAIL} has {balance_after.total_available_credits} credits")
            print(f"Credits added: {balance_after.total_available_credits - balance_before.total_available_credits}")
        
    except Exception as e:
        print(f"ERROR: Failed to add credits: {str(e)}")

# Execute the function
add_credits_to_user()

# Exit the shell
exit()