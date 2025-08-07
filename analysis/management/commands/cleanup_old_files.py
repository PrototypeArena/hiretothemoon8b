"""
Django management command to clean up old resume files.
Usage: python manage.py cleanup_old_files --days 7 --dry-run
"""

from django.core.management.base import BaseCommand
from analysis.file_cleanup import ResumeFileCleanup


class Command(BaseCommand):
    help = 'Clean up old resume files from completed/failed analyses'

    def add_arguments(self, parser):
        parser.add_argument(
            '--days',
            type=int,
            default=7,
            help='Remove files older than this many days (default: 7)'
        )
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Show what would be cleaned without actually deleting files'
        )

    def handle(self, *args, **options):
        days = options['days']
        dry_run = options['dry_run']
        
        # Get current storage stats
        stats = ResumeFileCleanup.get_storage_stats()
        self.stdout.write(f"Current storage: {stats['total_files']} files, {stats['total_size_mb']} MB")
        
        if dry_run:
            self.stdout.write(self.style.WARNING(f"DRY RUN: Would clean files older than {days} days"))
            # TODO: Add dry-run logic to show what would be cleaned
        else:
            self.stdout.write(f"Cleaning files older than {days} days...")
            cleaned_count, error_count = ResumeFileCleanup.cleanup_old_files(days)
            
            self.stdout.write(
                self.style.SUCCESS(f"Successfully cleaned {cleaned_count} files")
            )
            
            if error_count > 0:
                self.stdout.write(
                    self.style.ERROR(f"Failed to clean {error_count} files")
                )
            
            # Show updated stats
            new_stats = ResumeFileCleanup.get_storage_stats()
            self.stdout.write(f"Updated storage: {new_stats['total_files']} files, {new_stats['total_size_mb']} MB")