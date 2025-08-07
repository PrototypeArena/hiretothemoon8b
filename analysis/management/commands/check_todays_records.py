"""
Check ALL records from today to understand timezone and data patterns
"""

from django.core.management.base import BaseCommand
from django.db import connection


class Command(BaseCommand):
    help = 'Check all records from today in all timezones'

    def handle(self, *args, **options):
        self.stdout.write('\n=== CHECKING ALL RECORDS FROM TODAY ===\n')
        
        # Check all records from today in different timezone interpretations
        self._check_all_todays_records()
        self._check_last_24_hours()
        self._check_user_9_records()
        self._check_deep_analysis_records()
        
    def _check_all_todays_records(self):
        """Check all analysis requests from 2025-06-01 (any timezone)"""
        self.stdout.write('\n--- ALL RECORDS FROM 2025-06-01 (ANY TIME) ---')
        
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id, status, analysis_level, perspective, created_at, task_id, user_id
                FROM analysis_requests 
                WHERE DATE(created_at) = '2025-06-01'
                ORDER BY created_at DESC;
            """)
            
            results = cursor.fetchall()
            if results:
                self.stdout.write(f"[FOUND] {len(results)} records from 2025-06-01:")
                for result in results:
                    req_id, status, level, perspective, created, task_id, user_id = result
                    self.stdout.write(f"  {str(req_id)[:8]}... | {status} | {level} | {perspective} | {created} | User:{user_id}")
            else:
                self.stdout.write("[NOT FOUND] No records from 2025-06-01")
    
    def _check_last_24_hours(self):
        """Check records from last 24 hours"""
        self.stdout.write('\n--- RECORDS FROM LAST 24 HOURS ---')
        
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id, status, analysis_level, created_at, task_id, user_id
                FROM analysis_requests 
                WHERE created_at >= NOW() - INTERVAL '24 hours'
                ORDER BY created_at DESC
                LIMIT 20;
            """)
            
            results = cursor.fetchall()
            if results:
                self.stdout.write(f"[FOUND] {len(results)} records from last 24 hours:")
                for result in results:
                    req_id, status, level, created, task_id, user_id = result
                    self.stdout.write(f"  {str(req_id)[:8]}... | {status} | {level} | {created} | User:{user_id}")
            else:
                self.stdout.write("[NOT FOUND] No records from last 24 hours")
    
    def _check_user_9_records(self):
        """Check records for user 9 (from the logs)"""
        self.stdout.write('\n--- RECORDS FOR USER 9 (FROM LOGS) ---')
        
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id, status, analysis_level, perspective, created_at, task_id,
                       resume_filename, LENGTH(job_description) as job_desc_len
                FROM analysis_requests 
                WHERE user_id = 9
                ORDER BY created_at DESC
                LIMIT 10;
            """)
            
            results = cursor.fetchall()
            if results:
                self.stdout.write(f"[FOUND] {len(results)} records for user 9:")
                for result in results:
                    req_id, status, level, perspective, created, task_id, filename, job_len = result
                    self.stdout.write(f"  {str(req_id)[:8]}... | {status} | {level} | {created}")
                    self.stdout.write(f"    File: {filename} | Job Desc: {job_len} chars | Task: {task_id}")
            else:
                self.stdout.write("[NOT FOUND] No records for user 9")
    
    def _check_deep_analysis_records(self):
        """Check ALL deep analysis records ever created"""
        self.stdout.write('\n--- ALL DEEP ANALYSIS RECORDS (EVER) ---')
        
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id, status, perspective, created_at, task_id, user_id,
                       CASE WHEN task_id = 'parallel_processing' THEN 'PARALLEL' 
                            ELSE 'OTHER' END as processing_type
                FROM analysis_requests 
                WHERE analysis_level = 'deep'
                ORDER BY created_at DESC
                LIMIT 10;
            """)
            
            results = cursor.fetchall()
            if results:
                self.stdout.write(f"[FOUND] {len(results)} deep analysis records:")
                for result in results:
                    req_id, status, perspective, created, task_id, user_id, proc_type = result
                    self.stdout.write(f"  {str(req_id)[:8]}... | {status} | {perspective} | {created} | {proc_type} | User:{user_id}")
                    
                    # Check if this has analysis results
                    cursor.execute("""
                        SELECT COUNT(*), 
                               SUM(CASE WHEN status = 'completed' THEN 1 ELSE 0 END) as completed,
                               SUM(CASE WHEN result_data ? 'raw_response' THEN 1 ELSE 0 END) as has_claude
                        FROM analysis_results 
                        WHERE request_id = %s;
                    """, [result[0]])
                    
                    counts = cursor.fetchone()
                    if counts:
                        total, completed, has_claude = counts
                        self.stdout.write(f"    Results: {total} total, {completed} completed, {has_claude} with Claude data")
            else:
                self.stdout.write("[NOT FOUND] No deep analysis records found")