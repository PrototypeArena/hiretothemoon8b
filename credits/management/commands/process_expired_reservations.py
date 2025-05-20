from django.core.management.base import BaseCommand
from django.utils import timezone
from django.db import transaction

from credits.services import CreditService
from credits.models import CreditReservation


class Command(BaseCommand):
    help = 'Process expired credit reservations and refund credits'

    def handle(self, *args, **options):
        self.stdout.write(self.style.HTTP_INFO('Starting to process expired credit reservations...'))

        start_time = timezone.now()
        processed_count = CreditService.process_expired_reservations()
        duration = timezone.now() - start_time

        self.stdout.write(
            self.style.SUCCESS(
                f'Successfully processed {processed_count} expired reservations in {duration.total_seconds():.2f} seconds'
            )
        )