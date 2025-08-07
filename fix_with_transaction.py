#!/usr/bin/env python3
"""
Fix stuck analysis with explicit transaction management.
"""

import os
import sys
import django

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hire_to_the_moon.settings')
django.setup()

from django.db import transaction
from django.utils import timezone
from analysis.models import AnalysisRequest, AnalysisResult

def fix_with_explicit_transactions():
    """Fix analysis by processing one component at a time with explicit commits"""
    analysis_id = "f56aad12-4267-49ee-bfc5-a1d2b137b911"
    
    print(f"Transaction-Safe Analysis Fix")
    print(f"=" * 40)
    
    try:
        # Get the analysis request  
        analysis_request = AnalysisRequest.objects.get(id=analysis_id)
        print(f"Found analysis: {analysis_request.id}")
        print(f"Current status: {analysis_request.status}")
        
        # Reset the main analysis status first
        with transaction.atomic():
            analysis_request.status = 'processing'
            analysis_request.started_at = timezone.now()
            analysis_request.error_message = None
            analysis_request.save()
            print(f"Reset main analysis status to processing")
        
        # Reset all component statuses
        with transaction.atomic():
            updated_count = analysis_request.results.update(
                status='pending',
                error_message=None,
                started_at=None,
                completed_at=None,
                result_data=None,
                score=None
            )
            print(f"Reset {updated_count} component statuses")
        
        # Test: Update one component to processing to verify database writes work
        with transaction.atomic():
            first_result = analysis_request.results.first()
            first_result.status = 'processing'
            first_result.started_at = timezone.now()
            first_result.save()
            print(f"Test: Set {first_result.analysis_type.component_type} to processing")
        
        # Verify the test change was saved
        first_result.refresh_from_db()
        print(f"Verification: {first_result.analysis_type.component_type} status is now: {first_result.status}")
        
        if first_result.status == 'processing':
            print("SUCCESS: Database writes are working correctly!")
            
            # Now let's try to run a single component through the orchestrator
            from analysis.deep.orchestrator import DeepAnalysisOrchestrator
            
            print(f"\nTesting orchestrator on single component...")
            orchestrator = DeepAnalysisOrchestrator()
            
            # Call the single analysis method directly
            try:
                with transaction.atomic():
                    success = orchestrator._process_single_analysis(analysis_request, first_result)
                    print(f"Single component processing result: {success}")
                    
                # Check result
                first_result.refresh_from_db()
                print(f"Component final status: {first_result.status}")
                if first_result.result_data:
                    print(f"Component has result data: {len(str(first_result.result_data))} chars")
                    
            except Exception as e:
                print(f"Error in single component processing: {str(e)}")
                import traceback
                traceback.print_exc()
                
        else:
            print("ERROR: Database writes are not working!")
        
    except Exception as e:
        print(f"Error: {str(e)}")
        import traceback
        traceback.print_exc()

if __name__ == '__main__':
    fix_with_explicit_transactions()