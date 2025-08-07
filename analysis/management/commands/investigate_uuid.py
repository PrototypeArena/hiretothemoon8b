"""
Critical Database Investigation Command for UUID f24ae60d-b908-4787-a890-bcd7e790929a
Examines the exact state of analysis data for the failed parallel processing case.
"""

import json
from django.core.management.base import BaseCommand
from django.db import connection
from analysis.models import AnalysisRequest, AnalysisResult, AnalysisType


class Command(BaseCommand):
    help = 'Investigate database state for UUID f24ae60d-b908-4787-a890-bcd7e790929a'

    def add_arguments(self, parser):
        parser.add_argument(
            '--uuid',
            type=str,
            default='f24ae60d-b908-4787-a890-bcd7e790929a',
            help='UUID to investigate'
        )

    def handle(self, *args, **options):
        uuid_to_investigate = options['uuid']
        
        self.stdout.write(self.style.SUCCESS(f'\n=== CRITICAL DATABASE INVESTIGATION FOR UUID: {uuid_to_investigate} ===\n'))
        
        # Step 1: Database Schema Discovery
        self._discover_database_schema()
        
        # Step 2: Search for UUID across all analysis tables
        self._search_uuid_across_tables(uuid_to_investigate)
        
        # Step 3: Detailed analysis of found records
        self._detailed_analysis_investigation(uuid_to_investigate)
        
        # Step 4: JSON storage analysis
        self._json_storage_analysis(uuid_to_investigate)
        
        # Step 5: Parallel processing state analysis
        self._parallel_processing_state_analysis(uuid_to_investigate)
        
        self.stdout.write(self.style.SUCCESS('\n=== INVESTIGATION COMPLETE ===\n'))

    def _discover_database_schema(self):
        """Discover the complete database schema for analysis tables"""
        self.stdout.write(self.style.WARNING('\n--- DATABASE SCHEMA DISCOVERY ---'))
        
        with connection.cursor() as cursor:
            # Get all analysis-related tables
            cursor.execute("""
                SELECT table_name 
                FROM information_schema.tables 
                WHERE table_schema = 'public' 
                AND table_name LIKE '%analysis%'
                ORDER BY table_name;
            """)
            
            tables = cursor.fetchall()
            self.stdout.write(f"Found {len(tables)} analysis-related tables:")
            
            for table in tables:
                table_name = table[0]
                self.stdout.write(f"\n[TABLE]: {table_name}")
                
                # Get column information
                cursor.execute("""
                    SELECT column_name, data_type, is_nullable, column_default
                    FROM information_schema.columns 
                    WHERE table_name = %s 
                    ORDER BY ordinal_position;
                """, [table_name])
                
                columns = cursor.fetchall()
                for col in columns:
                    col_name, data_type, nullable, default = col
                    self.stdout.write(f"  • {col_name} ({data_type}) - Nullable: {nullable}")

    def _search_uuid_across_tables(self, uuid_to_investigate):
        """Search for the UUID across all analysis tables"""
        self.stdout.write(self.style.WARNING(f'\n--- SEARCHING FOR UUID: {uuid_to_investigate} ---'))
        
        with connection.cursor() as cursor:
            # Search in analysis_requests table
            cursor.execute("""
                SELECT id, status, analysis_level, perspective, created_at, started_at, completed_at, 
                       task_id, error_message, overall_score, credit_cost
                FROM analysis_requests 
                WHERE id = %s;
            """, [uuid_to_investigate])
            
            request_data = cursor.fetchone()
            if request_data:
                self.stdout.write(f"[FOUND] in analysis_requests:")
                fields = ['id', 'status', 'analysis_level', 'perspective', 'created_at', 'started_at', 
                         'completed_at', 'task_id', 'error_message', 'overall_score', 'credit_cost']
                for i, field in enumerate(fields):
                    self.stdout.write(f"  {field}: {request_data[i]}")
            else:
                self.stdout.write("[NOT FOUND] in analysis_requests")
            
            # Search in analysis_results table
            cursor.execute("""
                SELECT ar.id, ar.status, ar.score, at.component_type, at.name, ar.created_at, 
                       ar.started_at, ar.completed_at, ar.error_message, ar.task_id
                FROM analysis_results ar
                JOIN analysis_types at ON ar.analysis_type_id = at.id
                WHERE ar.request_id = %s
                ORDER BY at.component_type;
            """, [uuid_to_investigate])
            
            results_data = cursor.fetchall()
            if results_data:
                self.stdout.write(f"\n[FOUND] {len(results_data)} records in analysis_results:")
                for result in results_data:
                    self.stdout.write(f"  Component: {result[3]} ({result[4]}) - Status: {result[1]} - Score: {result[2]}")
                    if result[8]:  # error_message
                        self.stdout.write(f"    Error: {result[8]}")
            else:
                self.stdout.write("[NOT FOUND] NO records found in analysis_results")

    def _detailed_analysis_investigation(self, uuid_to_investigate):
        """Detailed investigation using Django ORM"""
        self.stdout.write(self.style.WARNING(f'\n--- DETAILED DJANGO ORM INVESTIGATION ---'))
        
        try:
            # Get the main analysis request
            analysis_request = AnalysisRequest.objects.get(id=uuid_to_investigate)
            
            self.stdout.write(f"📋 ANALYSIS REQUEST DETAILS:")
            self.stdout.write(f"  Status: {analysis_request.status}")
            self.stdout.write(f"  Analysis Level: {analysis_request.analysis_level}")
            self.stdout.write(f"  Perspective: {analysis_request.perspective}")
            self.stdout.write(f"  Created: {analysis_request.created_at}")
            self.stdout.write(f"  Started: {analysis_request.started_at}")
            self.stdout.write(f"  Completed: {analysis_request.completed_at}")
            self.stdout.write(f"  Task ID: {analysis_request.task_id}")
            self.stdout.write(f"  Error: {analysis_request.error_message}")
            self.stdout.write(f"  Overall Score: {analysis_request.overall_score}")
            self.stdout.write(f"  Credit Cost: {analysis_request.credit_cost}")
            
            # Check PDF data
            has_pdf = bool(analysis_request.resume_pdf_data)
            pdf_size = len(analysis_request.resume_pdf_data) if analysis_request.resume_pdf_data else 0
            self.stdout.write(f"  Has PDF Data: {has_pdf} ({pdf_size} bytes)")
            self.stdout.write(f"  Resume Filename: {analysis_request.resume_filename}")
            
            # Check job description
            job_desc_length = len(analysis_request.job_description) if analysis_request.job_description else 0
            self.stdout.write(f"  Job Description Length: {job_desc_length} characters")
            
            # Get all analysis results
            results = AnalysisResult.objects.filter(request=analysis_request).select_related('analysis_type')
            
            self.stdout.write(f"\n📊 ANALYSIS RESULTS ({results.count()} total):")
            for result in results:
                self.stdout.write(f"\n  🔹 {result.analysis_type.component_type.upper()}:")
                self.stdout.write(f"    Status: {result.status}")
                self.stdout.write(f"    Score: {result.score}")
                self.stdout.write(f"    Started: {result.started_at}")
                self.stdout.write(f"    Completed: {result.completed_at}")
                self.stdout.write(f"    Task ID: {result.task_id}")
                if result.error_message:
                    self.stdout.write(f"    Error: {result.error_message}")
                
                # Check result_data content
                if result.result_data:
                    self.stdout.write(f"    Result Data Keys: {list(result.result_data.keys())}")
                    if 'raw_response' in result.result_data:
                        response_length = len(str(result.result_data['raw_response']))
                        self.stdout.write(f"    Claude Response Length: {response_length} characters")
                else:
                    self.stdout.write(f"    Result Data: None/Empty")
                    
        except AnalysisRequest.DoesNotExist:
            self.stdout.write(f"✗ AnalysisRequest with UUID {uuid_to_investigate} NOT FOUND")

    def _json_storage_analysis(self, uuid_to_investigate):
        """Analyze how Claude responses are stored in JSON fields"""
        self.stdout.write(self.style.WARNING(f'\n--- JSON STORAGE ANALYSIS ---'))
        
        with connection.cursor() as cursor:
            # Get result_data JSON content
            cursor.execute("""
                SELECT ar.id, at.component_type, ar.status, ar.result_data
                FROM analysis_results ar
                JOIN analysis_types at ON ar.analysis_type_id = at.id
                WHERE ar.request_id = %s
                ORDER BY at.component_type;
            """, [uuid_to_investigate])
            
            json_data = cursor.fetchall()
            if json_data:
                self.stdout.write(f"📄 JSON STORAGE DETAILS:")
                for row in json_data:
                    result_id, component, status, result_data = row
                    self.stdout.write(f"\n  Component: {component}")
                    self.stdout.write(f"    Result ID: {result_id}")
                    self.stdout.write(f"    Status: {status}")
                    
                    if result_data:
                        self.stdout.write(f"    JSON Keys: {list(result_data.keys())}")
                        
                        # Check for Claude response
                        if 'raw_response' in result_data:
                            response = result_data['raw_response']
                            response_preview = str(response)[:200] + "..." if len(str(response)) > 200 else str(response)
                            self.stdout.write(f"    Claude Response Preview: {response_preview}")
                            self.stdout.write(f"    Claude Response Length: {len(str(response))} characters")
                        else:
                            self.stdout.write(f"    No 'raw_response' key found")
                            self.stdout.write(f"    Full JSON: {result_data}")
                    else:
                        self.stdout.write(f"    JSON Data: NULL/Empty")

    def _parallel_processing_state_analysis(self, uuid_to_investigate):
        """Analyze the state of parallel processing for this UUID"""
        self.stdout.write(self.style.WARNING(f'\n--- PARALLEL PROCESSING STATE ANALYSIS ---'))
        
        with connection.cursor() as cursor:
            # Count components by status
            cursor.execute("""
                SELECT ar.status, COUNT(*) as count
                FROM analysis_results ar
                WHERE ar.request_id = %s
                GROUP BY ar.status
                ORDER BY ar.status;
            """, [uuid_to_investigate])
            
            status_counts = cursor.fetchall()
            self.stdout.write(f"📊 COMPONENT STATUS DISTRIBUTION:")
            total_components = 0
            for status, count in status_counts:
                self.stdout.write(f"  {status}: {count} components")
                total_components += count
            
            self.stdout.write(f"  TOTAL: {total_components} components")
            
            # Check for any components that have Claude responses but are marked as failed/pending
            cursor.execute("""
                SELECT at.component_type, ar.status, 
                       CASE 
                         WHEN ar.result_data IS NOT NULL AND ar.result_data::text != '{}' THEN 'HAS_DATA'
                         ELSE 'NO_DATA'
                       END as has_data,
                       ar.started_at, ar.completed_at
                FROM analysis_results ar
                JOIN analysis_types at ON ar.analysis_type_id = at.id
                WHERE ar.request_id = %s
                ORDER BY at.component_type;
            """, [uuid_to_investigate])
            
            component_details = cursor.fetchall()
            self.stdout.write(f"\n🔍 DETAILED COMPONENT STATE:")
            for component, status, has_data, started, completed in component_details:
                self.stdout.write(f"  {component}: Status={status}, Data={has_data}, Started={started}, Completed={completed}")
                
                # This is the key insight: If we have HAS_DATA but status is not 'completed',
                # that indicates the parallel processing received the Claude response but failed
                # to properly mark the future as completed
                if has_data == 'HAS_DATA' and status != 'completed':
                    self.stdout.write(f"    🚨 ANOMALY: Has Claude data but status is {status}")