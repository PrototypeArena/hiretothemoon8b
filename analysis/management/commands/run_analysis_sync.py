"""
Management command to run analysis synchronously for testing or when Celery is not available.
"""
import logging
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from analysis.models import AnalysisRequest
from analysis.services.sync_processor import SyncAnalysisProcessor

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = 'Run a specific analysis synchronously'

    def add_arguments(self, parser):
        parser.add_argument(
            'analysis_id',
            type=str,
            help='The ID of the analysis to process'
        )
        parser.add_argument(
            '--force',
            action='store_true',
            help='Force processing even if analysis is not in pending status'
        )

    def handle(self, *args, **options):
        analysis_id = options['analysis_id']
        force = options.get('force', False)
        
        try:
            # Get the analysis request
            analysis = AnalysisRequest.objects.get(id=analysis_id)
            
            # Check status
            if not force and analysis.status != 'pending':
                raise CommandError(f'Analysis {analysis_id} is not in pending status (current: {analysis.status}). Use --force to override.')
            
            self.stdout.write(f'Processing analysis {analysis_id}...')
            self.stdout.write(f'  User: {analysis.user.email}')
            self.stdout.write(f'  Level: {analysis.analysis_level}')
            self.stdout.write(f'  Status: {analysis.status}')
            
            # Process the analysis
            with transaction.atomic():
                result = SyncAnalysisProcessor.process_analysis_sync(
                    analysis_id=str(analysis.id),
                    analysis_level=analysis.analysis_level
                )
            
            # Refresh from database
            analysis.refresh_from_db()
            
            self.stdout.write(self.style.SUCCESS(f'Analysis completed with status: {analysis.status}'))
            
            if result.get('success'):
                self.stdout.write(self.style.SUCCESS('Analysis processed successfully!'))
            else:
                self.stdout.write(self.style.ERROR(f'Analysis failed: {result.get("error", "Unknown error")}'))
                
        except AnalysisRequest.DoesNotExist:
            raise CommandError(f'Analysis with ID {analysis_id} does not exist')
        except Exception as e:
            raise CommandError(f'Error processing analysis: {str(e)}')