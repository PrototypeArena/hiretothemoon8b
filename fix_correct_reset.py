#!/usr/bin/env python3
"""
Correctly fix stuck analysis by resetting with proper default values.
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
from analysis.deep.orchestrator import DeepAnalysisOrchestrator

def fix_analysis_correctly():
    """Fix analysis with correct default values for result_data"""
    analysis_id = "f56aad12-4267-49ee-bfc5-a1d2b137b911"
    
    print(f"Correct Analysis Fix")
    print(f"=" * 30)
    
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
            print(f"Reset main analysis status")
        
        # Reset all component statuses with CORRECT defaults
        with transaction.atomic():
            # Instead of using update(), iterate through each result to set proper defaults
            results = analysis_request.results.all()
            for result in results:
                result.status = 'pending'
                result.error_message = None
                result.started_at = None
                result.completed_at = None
                result.result_data = {}  # Empty dict, not None!
                result.score = None
                result.progress = 0.0
                result.save()
            
            print(f"Reset {results.count()} components with correct defaults")
        
        # Verify the reset worked
        first_result = analysis_request.results.first()
        first_result.refresh_from_db()
        print(f"Verification: {first_result.analysis_type.component_type} status: {first_result.status}")
        print(f"Result data type: {type(first_result.result_data)}")
        
        # Now run the orchestrator
        print(f"\nStarting orchestrator processing...")
        orchestrator = DeepAnalysisOrchestrator()
        
        processing_results = orchestrator.process_all_analyses(str(analysis_request.id))
        
        print(f"\nProcessing completed!")
        print(f"Results:")
        
        successful_count = 0
        for component, success in processing_results.items():
            status = "SUCCESS" if success else "FAILED"
            print(f"  {component}: {status}")
            if success:
                successful_count += 1
        
        # Final status check
        analysis_request.refresh_from_db()
        print(f"\nFinal analysis status: {analysis_request.status}")
        print(f"Successful components: {successful_count}/{len(processing_results)}")
        
        return successful_count > 0
        
    except Exception as e:
        print(f"Error: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = fix_analysis_correctly()
    if success:
        print("\nANALYSIS FIX COMPLETED SUCCESSFULLY!")
    else:
        print("\nAnalysis fix failed!")