from django.core.management.base import BaseCommand
from django.contrib.auth import get_user_model
from credits.services import CreditService
from django.db import transaction

User = get_user_model()

class Command(BaseCommand):
    help = 'Add credits to a user account'

    def add_arguments(self, parser):
        parser.add_argument('email', type=str, help='User email')
        parser.add_argument('amount', type=int, help='Number of credits to add')
        parser.add_argument('--reason', type=str, default='Manual credit allocation for testing', 
                          help='Reason for adding credits')

    @transaction.atomic
    def handle(self, *args, **options):
        email = options['email']
        amount = options['amount']
        reason = options['reason']
        
        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            self.stdout.write(self.style.ERROR(f'User with email {email} does not exist'))
            return
        
        try:
            # Add credits to the user account
            transaction = CreditService.adjust_credits(
                user=user,
                amount=amount,
                reason=reason,
                admin_user=None
            )
            
            self.stdout.write(self.style.SUCCESS(
                f'Successfully added {amount} credits to {email}. '
                f'Transaction ID: {transaction.id}'
            ))
            
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error adding credits: {str(e)}'))