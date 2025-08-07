"""
Find Recent Analysis Requests to Identify the Correct UUID for Investigation
"""

from django.core.management.base import BaseCommand
from django.db import connection
from analysis.models import AnalysisRequest, AnalysisResult


class Command(BaseCommand):
    help = 'Find recent analysis requests to identify the correct UUID'

    def handle(self, *args, **options):
        self.stdout.write('\n=== FINDING RECENT ANALYSIS REQUESTS ===\n')
        
        # Find recent deep analysis requests
        self._find_recent_deep_analysis()
        
        # Find recent failed analysis requests
        self._find_recent_failed_analysis()
        
        # Find any analysis requests with parallel processing
        self._find_parallel_processing_analysis()
        
        self.stdout.write('\n=== SEARCH COMPLETE ===\n')

    def _find_recent_deep_analysis(self):
        """Find recent deep analysis requests"""
        self.stdout.write('\n--- RECENT DEEP ANALYSIS REQUESTS ---')
        
        try:
            recent_deep = AnalysisRequest.objects.filter(
                analysis_level='deep'
            ).order_by('-created_at')[:10]
            
            if recent_deep:
                self.stdout.write(f"Found {recent_deep.count()} recent deep analysis requests:")
                for req in recent_deep:
                    self.stdout.write(f"\n  UUID: {req.id}")
                    self.stdout.write(f"  Status: {req.status}")
                    self.stdout.write(f"  Created: {req.created_at}")
                    self.stdout.write(f"  Started: {req.started_at}")
                    self.stdout.write(f"  Completed: {req.completed_at}")
                    self.stdout.write(f"  Task ID: {req.task_id}")
                    if req.error_message:
                        self.stdout.write(f"  Error: {req.error_message[:200]}...")
                    
                    # Count results
                    result_count = req.results.count()
                    completed_count = req.results.filter(status='completed').count()
                    self.stdout.write(f"  Results: {completed_count}/{result_count} completed")
            else:
                self.stdout.write("No deep analysis requests found")
                
        except Exception as e:
            self.stdout.write(f"Error: {e}")

    def _find_recent_failed_analysis(self):
        """Find recent failed analysis requests"""
        self.stdout.write('\n--- RECENT FAILED ANALYSIS REQUESTS ---')
        
        try:
            recent_failed = AnalysisRequest.objects.filter(
                status='failed'
            ).order_by('-created_at')[:10]
            
            if recent_failed:
                self.stdout.write(f"Found {recent_failed.count()} recent failed analysis requests:")
                for req in recent_failed:
                    self.stdout.write(f"\n  UUID: {req.id}")
                    self.stdout.write(f"  Level: {req.analysis_level}")
                    self.stdout.write(f"  Status: {req.status}")
                    self.stdout.write(f"  Created: {req.created_at}")
                    self.stdout.write(f"  Error: {req.error_message[:200] if req.error_message else 'None'}...")
            else:
                self.stdout.write("No failed analysis requests found")
                
        except Exception as e:
            self.stdout.write(f"Error: {e}")

    def _find_parallel_processing_analysis(self):
        """Find analysis requests that might be from parallel processing"""
        self.stdout.write('\n--- PARALLEL PROCESSING ANALYSIS ---')
        
        try:
            # Look for requests with task_id = 'parallel_processing'
            parallel_requests = AnalysisRequest.objects.filter(
                task_id='parallel_processing'
            ).order_by('-created_at')[:10]
            
            if parallel_requests:
                self.stdout.write(f"Found {parallel_requests.count()} parallel processing requests:")
                for req in parallel_requests:
                    self.stdout.write(f"\n  UUID: {req.id}")
                    self.stdout.write(f"  Status: {req.status}")
                    self.stdout.write(f"  Created: {req.created_at}")
                    self.stdout.write(f"  Task ID: {req.task_id}")
                    
                    # Count results by status
                    results = req.results.all()
                    status_counts = {}
                    for result in results:
                        status_counts[result.status] = status_counts.get(result.status, 0) + 1
                    
                    self.stdout.write(f"  Component Status: {status_counts}")
            else:
                self.stdout.write("No parallel processing requests found")
                
            # Also check for any requests with multiple analysis results (indicating deep analysis)
            with connection.cursor() as cursor:
                cursor.execute("""
                    SELECT ar.id, ar.status, ar.created_at, ar.task_id, COUNT(res.id) as result_count
                    FROM analysis_requests ar
                    LEFT JOIN analysis_results res ON ar.id = res.request_id
                    WHERE ar.analysis_level = 'deep'
                    GROUP BY ar.id, ar.status, ar.created_at, ar.task_id
                    HAVING COUNT(res.id) >= 5
                    ORDER BY ar.created_at DESC
                    LIMIT 10;
                """)
                
                multi_results = cursor.fetchall()
                if multi_results:
                    self.stdout.write(f"\n--- REQUESTS WITH MULTIPLE RESULTS (DEEP ANALYSIS) ---")
                    for row in multi_results:
                        req_id, status, created_at, task_id, result_count = row
                        self.stdout.write(f"  UUID: {req_id}")
                        self.stdout.write(f"  Status: {status}")
                        self.stdout.write(f"  Created: {created_at}")
                        self.stdout.write(f"  Task ID: {task_id}")
                        self.stdout.write(f"  Result Count: {result_count}")
                
        except Exception as e:
            self.stdout.write(f"Error: {e}")