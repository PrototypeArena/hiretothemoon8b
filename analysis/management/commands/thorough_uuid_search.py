"""
Thorough UUID Search - Check ALL possible states and tables
"""

from django.core.management.base import BaseCommand
from django.db import connection


class Command(BaseCommand):
    help = 'Thorough search for UUID in all possible states'

    def handle(self, *args, **options):
        target_uuid = 'f24ae60d-b908-4787-a890-bcd7e790929a'
        
        self.stdout.write(f'\n=== THOROUGH SEARCH FOR {target_uuid} ===\n')
        
        # Search in ALL possible states
        self._search_all_analysis_requests(target_uuid)
        self._search_all_analysis_results(target_uuid)
        self._search_for_partial_matches(target_uuid)
        self._check_recent_records_around_timeframe()
        
    def _search_all_analysis_requests(self, uuid):
        """Search analysis_requests with ALL status values"""
        self.stdout.write('\n--- SEARCHING analysis_requests (ALL STATUSES) ---')
        
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id, status, analysis_level, perspective, created_at, started_at, 
                       completed_at, task_id, error_message
                FROM analysis_requests 
                WHERE id = %s;
            """, [uuid])
            
            result = cursor.fetchone()
            if result:
                self.stdout.write(f"[FOUND] UUID {uuid}:")
                fields = ['id', 'status', 'analysis_level', 'perspective', 'created_at', 
                         'started_at', 'completed_at', 'task_id', 'error_message']
                for i, field in enumerate(fields):
                    self.stdout.write(f"  {field}: {result[i]}")
            else:
                self.stdout.write(f"[NOT FOUND] UUID {uuid} in analysis_requests")
    
    def _search_all_analysis_results(self, uuid):
        """Search for any analysis_results with this request_id"""
        self.stdout.write('\n--- SEARCHING analysis_results (BY REQUEST_ID) ---')
        
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT ar.id, ar.status, at.component_type, ar.score, ar.created_at,
                       ar.started_at, ar.completed_at, ar.error_message,
                       CASE WHEN ar.result_data ? 'raw_response' THEN 'HAS_CLAUDE_DATA' 
                            ELSE 'NO_CLAUDE_DATA' END as has_data
                FROM analysis_results ar
                JOIN analysis_types at ON ar.analysis_type_id = at.id
                WHERE ar.request_id = %s
                ORDER BY at.component_type;
            """, [uuid])
            
            results = cursor.fetchall()
            if results:
                self.stdout.write(f"[FOUND] {len(results)} analysis results for request {uuid}:")
                for result in results:
                    result_id, status, component, score, created, started, completed, error, has_data = result
                    self.stdout.write(f"  {component}: status={status}, score={score}, data={has_data}")
                    if error:
                        self.stdout.write(f"    Error: {error}")
            else:
                self.stdout.write(f"[NOT FOUND] No analysis results for request {uuid}")
    
    def _search_for_partial_matches(self, uuid):
        """Search for partial UUID matches in case there's corruption"""
        self.stdout.write('\n--- SEARCHING FOR PARTIAL UUID MATCHES ---')
        
        uuid_parts = uuid.split('-')
        first_part = uuid_parts[0]  # f24ae60d
        
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id, status, created_at, task_id
                FROM analysis_requests 
                WHERE id::text LIKE %s
                ORDER BY created_at DESC
                LIMIT 10;
            """, [f"{first_part}%"])
            
            results = cursor.fetchall()
            if results:
                self.stdout.write(f"[FOUND] Partial matches for {first_part}:")
                for result in results:
                    self.stdout.write(f"  {result[0]} - {result[1]} - {result[2]}")
            else:
                self.stdout.write(f"[NOT FOUND] No partial matches for {first_part}")
    
    def _check_recent_records_around_timeframe(self):
        """Check for any records created around the time of failure (12:03-12:06)"""
        self.stdout.write('\n--- CHECKING RECORDS AROUND FAILURE TIME (12:03-12:06) ---')
        
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id, status, analysis_level, created_at, task_id
                FROM analysis_requests 
                WHERE created_at BETWEEN '2025-06-01 12:03:00' AND '2025-06-01 12:06:00'
                ORDER BY created_at DESC;
            """)
            
            results = cursor.fetchall()
            if results:
                self.stdout.write(f"[FOUND] {len(results)} requests in timeframe:")
                for result in results:
                    req_id, status, level, created, task_id = result
                    self.stdout.write(f"  {req_id[:8]}... - {status} - {level} - {created} - {task_id}")
                    
                    # If this is a deep analysis request, check its results
                    if level == 'deep':
                        cursor.execute("""
                            SELECT COUNT(*), 
                                   SUM(CASE WHEN status = 'completed' THEN 1 ELSE 0 END) as completed_count,
                                   SUM(CASE WHEN result_data ? 'raw_response' THEN 1 ELSE 0 END) as has_claude_count
                            FROM analysis_results 
                            WHERE request_id = %s;
                        """, [req_id])
                        
                        count_result = cursor.fetchone()
                        if count_result:
                            total, completed, has_claude = count_result
                            self.stdout.write(f"    Results: {total} total, {completed} completed, {has_claude} with Claude data")
            else:
                self.stdout.write("[NOT FOUND] No requests in timeframe")