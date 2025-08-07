"""
File cleanup utility for managing resume storage.
Automatically cleans up old resume files after analysis completion.
"""

import os
import logging
from datetime import datetime, timedelta
from django.conf import settings
from django.core.management.base import BaseCommand
from analysis.models import AnalysisRequest

logger = logging.getLogger(__name__)


class ResumeFileCleanup:
    """
    Utility class for cleaning up old resume files.
    """
    
    @staticmethod
    def cleanup_old_files(days_old=7):
        """
        Remove resume files older than specified days.
        Only removes files for completed or failed analyses.
        """
        cutoff_date = datetime.now() - timedelta(days=days_old)
        
        # Get completed/failed analyses older than cutoff
        old_analyses = AnalysisRequest.objects.filter(
            created_at__lt=cutoff_date,
            status__in=['completed', 'failed'],
            resume_file__isnull=False
        )
        
        cleaned_count = 0
        error_count = 0
        
        for analysis in old_analyses:
            try:
                if analysis.resume_file and os.path.exists(analysis.resume_file.path):
                    file_path = analysis.resume_file.path
                    os.remove(file_path)
                    
                    # Clear the file field
                    analysis.resume_file = None
                    analysis.save(update_fields=['resume_file'])
                    
                    cleaned_count += 1
                    logger.info(f"Cleaned up file for analysis {analysis.id}")
                    
            except Exception as e:
                error_count += 1
                logger.error(f"Error cleaning file for analysis {analysis.id}: {e}")
        
        return cleaned_count, error_count
    
    @staticmethod
    def get_storage_stats():
        """
        Get current storage statistics.
        """
        media_root = settings.MEDIA_ROOT
        resume_dir = os.path.join(media_root, 'resumes')
        
        if not os.path.exists(resume_dir):
            return {'total_files': 0, 'total_size_mb': 0}
        
        total_files = 0
        total_size = 0
        
        for root, dirs, files in os.walk(resume_dir):
            for file in files:
                file_path = os.path.join(root, file)
                if os.path.exists(file_path):
                    total_files += 1
                    total_size += os.path.getsize(file_path)
        
        return {
            'total_files': total_files,
            'total_size_mb': round(total_size / (1024 * 1024), 2)
        }