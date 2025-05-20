from django.core.management.base import BaseCommand
from django.core.management import call_command
from django.db import transaction


class Command(BaseCommand):
    help = 'Load initial analysis types data'

    def add_arguments(self, parser):
        parser.add_argument(
            '--force',
            action='store_true',
            help='Force load even if data already exists',
        )

    @transaction.atomic
    def handle(self, *args, **options):
        from analysis.models import AnalysisType
        
        # Check if we already have analysis types
        existing_count = AnalysisType.objects.count()
        
        if existing_count > 0 and not options['force']:
            self.stdout.write(
                self.style.WARNING(f'Found {existing_count} existing analysis types. Use --force to overwrite.')
            )
            return
        
        # Load the fixture data
        self.stdout.write(self.style.NOTICE('Loading analysis types...'))
        
        call_command(
            'loaddata',
            'analysis_types.json',
            app_label='analysis',
            verbosity=1
        )
        
        # Verify results
        new_count = AnalysisType.objects.count()
        self.stdout.write(
            self.style.SUCCESS(f'Successfully loaded {new_count} analysis types.')
        )