#!/usr/bin/env python3
"""
Safe user deletion script for HireToTheMoon backend.
This script safely deletes a user and all related data from the database.

⚠️  WARNING: This operation is IRREVERSIBLE ⚠️
All user data including profiles, subscriptions, credits, analyses, and audit logs will be permanently deleted.

Usage:
    python delete_user.py --email feedback@prototypearena.ai --dry-run
    python delete_user.py --email feedback@prototypearena.ai --confirm

Required flags:
    --email: Email of the user to delete
    --confirm: Required to actually perform the deletion (omit for dry-run)
"""

import os
import sys
import django
from datetime import datetime
import argparse

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hire_to_the_moon.settings')
django.setup()

from django.contrib.auth import get_user_model
from django.db import transaction
from django.utils import timezone
from user_accounts.models import UserProfile
from subscriptions.models import UserSubscription
from credits.models import CreditBalance, CreditTransaction, CreditReservation
from analysis.models import AnalysisRequest, AnalysisResult
from authentication.models import AuthToken
from audit.models import AuthAuditLog

User = get_user_model()

class UserDeletionReport:
    """Report class to track what will be/was deleted"""
    
    def __init__(self):
        self.user_info = {}
        self.counts = {
            'user_profile': 0,
            'user_subscription': 0,
            'credit_balance': 0,
            'credit_transactions': 0,
            'credit_reservations': 0,
            'analysis_requests': 0,
            'analysis_results': 0,
            'auth_tokens': 0,
            'auth_audit_logs': 0
        }
        self.data_details = {}
    
    def add_user_info(self, user):
        """Add basic user information"""
        self.user_info = {
            'id': user.id,
            'email': user.email,
            'created_at': user.created_at.isoformat() if user.created_at else 'Unknown',
            'last_login': user.last_login.isoformat() if user.last_login else 'Never',
            'is_active': user.is_active,
            'account_status': user.account_status,
            'subscription_status': user.subscription_status,
            'email_verified': user.email_verified,
            'is_admin': user.is_admin
        }
    
    def add_profile_info(self, profile):
        """Add profile information"""
        if profile:
            self.data_details['profile'] = {
                'full_name': profile.full_name,
                'profile_type': profile.profile_type,
                'company_name': profile.company_name,
                'phone_number': profile.phone_number
            }
            self.counts['user_profile'] = 1
    
    def add_subscription_info(self, subscription):
        """Add subscription information"""
        if subscription:
            self.data_details['subscription'] = {
                'plan_name': subscription.plan.name,
                'plan_type': subscription.plan.plan_type,
                'status': subscription.status,
                'start_date': subscription.start_date.isoformat(),
                'current_period_credits': subscription.current_period_credits,
                'current_period_credits_used': subscription.current_period_credits_used
            }
            self.counts['user_subscription'] = 1
    
    def add_credits_info(self, credit_balance, transactions, reservations):
        """Add credits information"""
        if credit_balance:
            self.data_details['credits'] = {
                'subscription_credits_total': credit_balance.subscription_credits_total,
                'subscription_credits_used': credit_balance.subscription_credits_used,
                'purchased_credits_total': credit_balance.purchased_credits_total,
                'purchased_credits_used': credit_balance.purchased_credits_used,
                'total_available': credit_balance.total_available_credits
            }
            self.counts['credit_balance'] = 1
        
        self.counts['credit_transactions'] = transactions.count()
        self.counts['credit_reservations'] = reservations.count()
    
    def add_analysis_info(self, requests, results):
        """Add analysis information"""
        self.counts['analysis_requests'] = requests.count()
        self.counts['analysis_results'] = results.count()
        
        if requests.exists():
            self.data_details['analyses'] = {
                'total_requests': requests.count(),
                'by_level': {
                    'essential': requests.filter(analysis_level='essential').count(),
                    'deep': requests.filter(analysis_level='deep').count()
                },
                'by_status': {
                    'completed': requests.filter(status='completed').count(),
                    'failed': requests.filter(status='failed').count(),
                    'pending': requests.filter(status='pending').count(),
                    'processing': requests.filter(status='processing').count()
                }
            }
    
    def add_auth_info(self, tokens, audit_logs):
        """Add authentication information"""
        self.counts['auth_tokens'] = tokens.count()
        self.counts['auth_audit_logs'] = audit_logs.count()
    
    def print_report(self, dry_run=True):
        """Print comprehensive deletion report"""
        action = "WOULD BE DELETED" if dry_run else "DELETED"
        
        print(f"\n{'='*60}")
        print(f"USER DELETION REPORT - {action}")
        print(f"{'='*60}")
        
        print(f"\n📋 USER INFORMATION:")
        print(f"   ID: {self.user_info['id']}")
        print(f"   Email: {self.user_info['email']}")
        print(f"   Created: {self.user_info['created_at']}")
        print(f"   Last Login: {self.user_info['last_login']}")
        print(f"   Status: {self.user_info['account_status']} ({'Active' if self.user_info['is_active'] else 'Inactive'})")
        print(f"   Subscription: {self.user_info['subscription_status']}")
        print(f"   Email Verified: {self.user_info['email_verified']}")
        print(f"   Admin: {self.user_info['is_admin']}")
        
        if 'profile' in self.data_details:
            profile = self.data_details['profile']
            print(f"\n👤 PROFILE DATA:")
            print(f"   Name: {profile['full_name'] or 'Not set'}")
            print(f"   Type: {profile['profile_type']}")
            print(f"   Company: {profile['company_name'] or 'Not set'}")
            print(f"   Phone: {profile['phone_number'] or 'Not set'}")
        
        if 'subscription' in self.data_details:
            sub = self.data_details['subscription']
            print(f"\n💳 SUBSCRIPTION DATA:")
            print(f"   Plan: {sub['plan_name']} ({sub['plan_type']})")
            print(f"   Status: {sub['status']}")
            print(f"   Started: {sub['start_date']}")
            print(f"   Credits: {sub['current_period_credits_used']}/{sub['current_period_credits']} used")
        
        if 'credits' in self.data_details:
            credits = self.data_details['credits']
            print(f"\n🪙 CREDITS DATA:")
            print(f"   Subscription Credits: {credits['subscription_credits_used']}/{credits['subscription_credits_total']} used")
            print(f"   Purchased Credits: {credits['purchased_credits_used']}/{credits['purchased_credits_total']} used")
            print(f"   Available: {credits['total_available']} credits")
        
        if 'analyses' in self.data_details:
            analyses = self.data_details['analyses']
            print(f"\n📊 ANALYSIS DATA:")
            print(f"   Total Requests: {analyses['total_requests']}")
            print(f"   By Level: Essential={analyses['by_level']['essential']}, Deep={analyses['by_level']['deep']}")
            print(f"   By Status: Completed={analyses['by_status']['completed']}, Failed={analyses['by_status']['failed']}, Pending={analyses['by_status']['pending']}")
        
        print(f"\n🗑️  DELETION SUMMARY:")
        total_records = sum(self.counts.values())
        for model, count in self.counts.items():
            if count > 0:
                print(f"   {model.replace('_', ' ').title()}: {count} record(s)")
        
        print(f"\n   TOTAL RECORDS TO DELETE: {total_records}")
        
        if dry_run:
            print(f"\n⚠️  This was a DRY RUN - no data was actually deleted")
            print(f"   To perform the actual deletion, run with --confirm flag")
        else:
            print(f"\n✅ Deletion completed successfully!")
        
        print(f"{'='*60}\n")


def analyze_user_data(email):
    """Analyze user data and return deletion report"""
    try:
        user = User.objects.get(email=email)
    except User.DoesNotExist:
        print(f"❌ ERROR: User with email '{email}' not found")
        return None
    
    report = UserDeletionReport()
    report.add_user_info(user)
    
    # Get related data
    try:
        profile = user.profile
        report.add_profile_info(profile)
    except UserProfile.DoesNotExist:
        report.add_profile_info(None)
    
    try:
        subscription = user.subscription
        report.add_subscription_info(subscription)
    except UserSubscription.DoesNotExist:
        report.add_subscription_info(None)
    
    try:
        credit_balance = user.credit_balance
    except:
        credit_balance = None
    
    credit_transactions = user.credit_transactions.all()
    credit_reservations = user.credit_reservations.all()
    report.add_credits_info(credit_balance, credit_transactions, credit_reservations)
    
    analysis_requests = user.analysis_requests.all()
    analysis_results = AnalysisResult.objects.filter(request__user=user)
    report.add_analysis_info(analysis_requests, analysis_results)
    
    auth_tokens = user.auth_tokens.all()
    auth_audit_logs = user.audit_logs.all()
    report.add_auth_info(auth_tokens, auth_audit_logs)
    
    return report, user


def delete_user_data(user, report):
    """Safely delete all user data"""
    print(f"🗑️  Starting deletion process for user: {user.email}")
    
    with transaction.atomic():
        deleted_counts = {}
        
        # 1. Delete Analysis Results (must be done before Analysis Requests due to FK)
        analysis_results = AnalysisResult.objects.filter(request__user=user)
        count = analysis_results.count()
        if count > 0:
            analysis_results.delete()
            deleted_counts['analysis_results'] = count
            print(f"   ✓ Deleted {count} analysis results")
        
        # 2. Delete Analysis Requests
        analysis_requests = user.analysis_requests.all()
        count = analysis_requests.count()
        if count > 0:
            analysis_requests.delete()
            deleted_counts['analysis_requests'] = count
            print(f"   ✓ Deleted {count} analysis requests")
        
        # 3. Delete Credit Reservations
        credit_reservations = user.credit_reservations.all()
        count = credit_reservations.count()
        if count > 0:
            credit_reservations.delete()
            deleted_counts['credit_reservations'] = count
            print(f"   ✓ Deleted {count} credit reservations")
        
        # 4. Delete Credit Transactions
        credit_transactions = user.credit_transactions.all()
        count = credit_transactions.count()
        if count > 0:
            credit_transactions.delete()
            deleted_counts['credit_transactions'] = count
            print(f"   ✓ Deleted {count} credit transactions")
        
        # 5. Delete Credit Balance
        try:
            credit_balance = user.credit_balance
            credit_balance.delete()
            deleted_counts['credit_balance'] = 1
            print(f"   ✓ Deleted credit balance")
        except:
            pass
        
        # 6. Delete Auth Tokens
        auth_tokens = user.auth_tokens.all()
        count = auth_tokens.count()
        if count > 0:
            auth_tokens.delete()
            deleted_counts['auth_tokens'] = count
            print(f"   ✓ Deleted {count} auth tokens")
        
        # 7. Delete Auth Audit Logs
        auth_audit_logs = user.audit_logs.all()
        count = auth_audit_logs.count()
        if count > 0:
            auth_audit_logs.delete()
            deleted_counts['auth_audit_logs'] = count
            print(f"   ✓ Deleted {count} audit log entries")
        
        # 8. Delete User Subscription
        try:
            subscription = user.subscription
            subscription.delete()
            deleted_counts['user_subscription'] = 1
            print(f"   ✓ Deleted user subscription")
        except UserSubscription.DoesNotExist:
            pass
        
        # 9. Delete User Profile
        try:
            profile = user.profile
            profile.delete()
            deleted_counts['user_profile'] = 1
            print(f"   ✓ Deleted user profile")
        except UserProfile.DoesNotExist:
            pass
        
        # 10. Finally, delete the User
        user.delete()
        deleted_counts['user'] = 1
        print(f"   ✓ Deleted user account")
        
        total_deleted = sum(deleted_counts.values())
        print(f"\n✅ Successfully deleted {total_deleted} total records")
        
        return deleted_counts


def confirm_deletion(email, user_info):
    """Multi-step confirmation process"""
    print(f"\n⚠️  WARNING: You are about to PERMANENTLY DELETE user '{email}'")
    print(f"   User ID: {user_info['id']}")
    print(f"   Account Type: {user_info.get('profile', {}).get('profile_type', 'Unknown')}")
    print(f"   Created: {user_info['created_at']}")
    print(f"   This action cannot be undone!")
    
    # First confirmation
    response1 = input(f"\nType 'DELETE' to confirm you want to delete this user: ").strip()
    if response1 != "DELETE":
        print("❌ Deletion cancelled - incorrect confirmation")
        return False
    
    # Second confirmation with email
    response2 = input(f"Type the user's email '{email}' to confirm: ").strip()
    if response2 != email:
        print("❌ Deletion cancelled - email mismatch")
        return False
    
    # Final confirmation
    response3 = input(f"Type 'CONFIRM DELETE' for final confirmation: ").strip()
    if response3 != "CONFIRM DELETE":
        print("❌ Deletion cancelled - final confirmation failed")
        return False
    
    return True


def delete_user(email, dry_run=True):
    """
    Main deletion function - analyze and optionally delete user data
    
    Args:
        email (str): Email of the user to delete
        dry_run (bool): If True, show what would be deleted without deleting
    """
    print(f"🔍 Analyzing user data for: {email}")
    
    # Analyze user data
    result = analyze_user_data(email)
    if result is None:
        return False
    
    report, user = result
    
    # Show analysis report
    report.print_report(dry_run=dry_run)
    
    if dry_run:
        print(f"📋 Analysis complete. Run with --confirm to perform actual deletion.")
        return True
    
    # Confirm deletion
    if not confirm_deletion(email, report.user_info):
        return False
    
    # Perform deletion
    try:
        delete_user_data(user, report)
        print(f"\n🎉 User '{email}' has been successfully deleted from the database.")
        return True
    except Exception as e:
        print(f"\n❌ ERROR during deletion: {str(e)}")
        return False


def main():
    parser = argparse.ArgumentParser(
        description='Safely delete a user and all related data',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
WARNING: This operation is IRREVERSIBLE!

Examples:
  # Dry run (analyze only, no deletion)
  python delete_user.py --email feedback@prototypearena.ai

  # Actual deletion (requires confirmation)
  python delete_user.py --email feedback@prototypearena.ai --confirm
        """
    )
    
    parser.add_argument(
        '--email', 
        required=True, 
        help='Email of the user to delete'
    )
    
    parser.add_argument(
        '--confirm', 
        action='store_true', 
        help='Required flag to perform actual deletion (omit for dry-run)'
    )
    
    parser.add_argument(
        '--dry-run', 
        action='store_true', 
        help='Preview what would be deleted without deleting (default behavior)'
    )
    
    args = parser.parse_args()
    
    # Determine if this is a dry run
    dry_run = not args.confirm
    
    if dry_run:
        print(f"🔍 DRY RUN MODE - No data will be deleted")
    else:
        print(f"⚠️  DELETION MODE - Data will be permanently deleted!")
    
    success = delete_user(args.email, dry_run=dry_run)
    sys.exit(0 if success else 1)


if __name__ == '__main__':
    main()