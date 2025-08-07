import logging
from django.core.management.base import BaseCommand, CommandError
from django.conf import settings
from analysis.models import AnalysisRequest
from analysis.essential.task import process_essential_analysis

logger = logging.getLogger(__name__)


class Command(BaseCommand):
    help = 'Process pending analyses that are stuck or need to be retried'

    def add_arguments(self, parser):
        parser.add_argument(
            '--analysis-id',
            type=str,
            help='Specific analysis ID to process'
        )
        parser.add_argument(
            '--all',
            action='store_true',
            help='Process all pending analyses'
        )
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Show what would be processed without actually processing'
        )

    def handle(self, *args, **options):
        analysis_id = options.get('analysis_id')
        process_all = options.get('all')
        dry_run = options.get('dry_run')
        
        if not analysis_id and not process_all:
            raise CommandError('You must specify either --analysis-id or --all')
        
        # Check if Celery is configured properly
        try:
            from celery import current_app
            # Check if we can connect to the broker
            conn = current_app.connection()
            conn.ensure_connection(max_retries=1)
            self.stdout.write(self.style.SUCCESS('Celery broker (PostgreSQL) is available'))
        except Exception as e:
            self.stdout.write(self.style.WARNING(f'Celery broker connection issue: {e}'))
            if not dry_run:
                self.stdout.write(self.style.WARNING('Proceeding anyway - tasks will be queued in database'))
        
        # Get analyses to process
        if analysis_id:
            try:
                analyses = AnalysisRequest.objects.filter(
                    id=analysis_id,
                    status='pending',
                    task_id__isnull=True
                )
                if not analyses.exists():
                    raise CommandError(f'No pending analysis found with ID {analysis_id}')
            except Exception as e:
                raise CommandError(f'Invalid analysis ID: {e}')
        else:
            analyses = AnalysisRequest.objects.filter(
                status='pending',
                task_id__isnull=True
            )
        
        # Process analyses
        processed_count = 0
        failed_count = 0
        
        for analysis in analyses:
            try:
                self.stdout.write(f'\nProcessing analysis {analysis.id}:')
                self.stdout.write(f'  User: {analysis.user.email}')
                self.stdout.write(f'  Type: {analysis.analysis_level}')
                self.stdout.write(f'  Created: {analysis.created_at}')
                
                if dry_run:
                    self.stdout.write(self.style.SUCCESS('  [DRY RUN] Would process this analysis'))
                    processed_count += 1
                    continue
                
                # Start essential analysis task (only type supported)
                if analysis.analysis_level == 'essential':
                    task = process_essential_analysis.delay(str(analysis.id))
                    analysis.task_id = task.id
                    analysis.save(update_fields=['task_id'])
                    self.stdout.write(self.style.SUCCESS(f'  Started essential analysis task: {task.id}'))
                else:
                    self.stdout.write(self.style.ERROR(f'  Unsupported analysis level: {analysis.analysis_level}. Only essential analysis is supported.'))
                    failed_count += 1
                    continue
                
                processed_count += 1
                
            except Exception as e:
                self.stdout.write(self.style.ERROR(f'  Failed to process: {e}'))
                failed_count += 1
        
        # Summary
        self.stdout.write('\n' + '='*50)
        self.stdout.write(self.style.SUCCESS(f'Successfully processed: {processed_count} analyses'))
        if failed_count > 0:
            self.stdout.write(self.style.ERROR(f'Failed to process: {failed_count} analyses'))
        
        if dry_run:
            self.stdout.write(self.style.WARNING('\nThis was a dry run. No analyses were actually processed.'))