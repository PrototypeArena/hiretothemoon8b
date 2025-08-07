# ====================================================================
# VERIFY DEEP ANALYSIS DATABASE STORAGE - MANUAL VERIFICATION TOOL
# ====================================================================

from django.core.management.base import BaseCommand
from django.utils import timezone
from analysis.models import AnalysisRequest, AnalysisResult, AnalysisType
import json


class Command(BaseCommand):
    help = 'Verify that deep analysis results are correctly stored in database'

    def add_arguments(self, parser):
        parser.add_argument(
            '--uuid',
            type=str,
            help='Specific AnalysisRequest UUID to verify',
        )
        parser.add_argument(
            '--latest',
            action='store_true',
            help='Verify the latest deep analysis request',
        )

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('=== DEEP ANALYSIS DATABASE STORAGE VERIFICATION ==='))
        
        # Get the analysis request to verify
        if options['uuid']:
            try:
                analysis_request = AnalysisRequest.objects.get(
                    id=options['uuid'],
                    analysis_level='deep'
                )
            except AnalysisRequest.DoesNotExist:
                self.stdout.write(self.style.ERROR(f'Deep analysis request with UUID {options["uuid"]} not found'))
                return
        elif options['latest']:
            analysis_request = AnalysisRequest.objects.filter(
                analysis_level='deep'
            ).order_by('-created_at').first()
            
            if not analysis_request:
                self.stdout.write(self.style.ERROR('No deep analysis requests found'))
                return
        else:
            self.stdout.write(self.style.ERROR('Please specify --uuid or --latest'))
            return

        self.stdout.write(f'Verifying AnalysisRequest: {analysis_request.id}')
        self.stdout.write(f'Status: {analysis_request.status}')
        self.stdout.write(f'Created: {analysis_request.created_at}')
        self.stdout.write(f'Perspective: {analysis_request.perspective}')
        self.stdout.write('')

        # Expected deep analysis components
        expected_components = [
            'profile', 'skills', 'experience', 'culture', 'performance',
            'education', 'salary', 'turnover', 'agility', 'alignment'
        ]

        # Get all results for this request
        all_results = analysis_request.results.all().select_related('analysis_type')
        
        self.stdout.write(f'TOTAL RESULTS FOUND: {all_results.count()}/10 expected')
        self.stdout.write('=' * 80)

        # Verify each component
        found_components = set()
        completed_components = set()
        
        for result in all_results:
            component_type = result.analysis_type.component_type
            found_components.add(component_type)
            
            self.stdout.write(f'COMPONENT: {component_type.upper()}')
            self.stdout.write(f'  - AnalysisResult ID: {result.id}')
            self.stdout.write(f'  - Status: {result.status}')
            self.stdout.write(f'  - Score: {result.score}')
            self.stdout.write(f'  - Created: {result.created_at}')
            self.stdout.write(f'  - Completed: {result.completed_at}')
            
            # Check response storage (handle both string and dict formats)
            if result.result_data:
                if isinstance(result.result_data, str):
                    # New format: raw Gemini response as string
                    response_data = result.result_data
                    self.stdout.write(f'  - Gemini Response: STORED ({len(response_data):,} characters) [OK]')
                elif isinstance(result.result_data, dict):
                    # Legacy format: dictionary with 'claude_response' key
                    response_data = result.result_data.get('claude_response', '') or result.result_data.get('gemini_response', '')
                    if response_data:
                        self.stdout.write(f'  - Response (legacy): STORED ({len(response_data):,} characters) [OK]')
                    else:
                        self.stdout.write(self.style.ERROR(f'  - Response: NO DATA IN DICTIONARY [ERROR]'))
                        response_data = None
                else:
                    self.stdout.write(self.style.ERROR(f'  - Response: UNKNOWN FORMAT {type(result.result_data)} [ERROR]'))
                    response_data = None
                
                if response_data:
                    # Try to parse as JSON to verify structure
                    try:
                        json.loads(response_data)
                        self.stdout.write(f'  - JSON Validity: VALID JSON [OK]')
                    except json.JSONDecodeError as e:
                        self.stdout.write(self.style.WARNING(f'  - JSON Validity: INVALID JSON - {str(e)} [WARNING]'))
                    
                    # Show first 200 characters
                    preview = response_data[:200].replace('\n', ' ').strip()
                    self.stdout.write(f'  - Response Preview: {preview}...')
                    
                    if result.status == 'completed':
                        completed_components.add(component_type)
                else:
                    self.stdout.write(self.style.ERROR(f'  - Claude Response: NOT STORED [ERROR]'))
            else:
                self.stdout.write(self.style.ERROR(f'  - Result Data: EMPTY [ERROR]'))
            
            self.stdout.write('')

        # Check for missing components
        missing_components = set(expected_components) - found_components
        if missing_components:
            self.stdout.write(self.style.ERROR(f'MISSING COMPONENTS: {", ".join(missing_components)}'))
        else:
            self.stdout.write(self.style.SUCCESS('ALL 10 EXPECTED COMPONENTS FOUND [OK]'))

        # Summary
        self.stdout.write('')
        self.stdout.write('=' * 80)
        self.stdout.write('VERIFICATION SUMMARY:')
        self.stdout.write(f'Expected Components: {len(expected_components)}')
        self.stdout.write(f'Found Components: {len(found_components)}')
        self.stdout.write(f'Completed Components: {len(completed_components)}')
        self.stdout.write(f'Missing Components: {len(missing_components)}')
        
        if len(completed_components) == len(expected_components):
            self.stdout.write(self.style.SUCCESS('VERIFICATION RESULT: ALL COMPONENTS CORRECTLY STORED [PASS]'))
        else:
            self.stdout.write(self.style.ERROR(f'VERIFICATION RESULT: ONLY {len(completed_components)}/10 COMPONENTS STORED [FAIL]'))

        # Show the data structure that would be sent to frontend
        self.stdout.write('')
        self.stdout.write('=' * 80)
        self.stdout.write('FRONTEND API RESPONSE STRUCTURE:')
        
        frontend_response = {
            "id": str(analysis_request.id),
            "status": analysis_request.status,
            "overall_score": analysis_request.overall_score,
            "results": {},
            "metadata": {
                "total_components": len(expected_components),
                "completed_components": len(completed_components),
                "progress": len(completed_components) / len(expected_components)
            }
        }
        
        # Group results by component_type for frontend
        for result in all_results:
            component_type = result.analysis_type.component_type
            frontend_response["results"][component_type] = {
                "id": str(result.id),
                "status": result.status,
                "score": result.score,
                "result_data": result.result_data
            }
        
        # Show structure (without full Claude responses)
        structure_preview = {
            "id": frontend_response["id"],
            "status": frontend_response["status"],
            "results": {
                comp: {
                    "id": data["id"],
                    "status": data["status"],
                    "result_data": {"claude_response": f"[{len(data['result_data'].get('claude_response', '')):,} chars]"} if data["result_data"] else None
                }
                for comp, data in frontend_response["results"].items()
            },
            "metadata": frontend_response["metadata"]
        }
        
        self.stdout.write(json.dumps(structure_preview, indent=2))