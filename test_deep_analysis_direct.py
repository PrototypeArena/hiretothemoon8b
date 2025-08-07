#!/usr/bin/env python3
"""
Test the new direct deep analysis processing.
"""

import os
import sys
import django

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hire_to_the_moon.settings')
django.setup()

from analysis.models import AnalysisRequest, AnalysisResult
from analysis.deep.direct_processor import process_deep_analysis_direct

def test_direct_processing():
    """Test direct processing on a known analysis"""
    
    # Use the existing analysis that we know has good data
    analysis_id = "f56aad12-4267-49ee-bfc5-a1d2b137b911"
    
    print(f"Testing Direct Deep Analysis Processing")
    print(f"=" * 50)
    
    try:
        # Check initial state
        analysis_request = AnalysisRequest.objects.get(id=analysis_id)
        print(f"Analysis ID: {analysis_id}")
        print(f"User: {analysis_request.user.email}")
        print(f"Initial Status: {analysis_request.status}")
        print(f"PDF Data: {len(analysis_request.resume_pdf_data)} bytes")
        print(f"Job Description: {len(analysis_request.job_description)} chars")
        
        # Check components
        results = analysis_request.results.all()
        print(f"Components: {results.count()}")
        
        for result in results:
            print(f"  - {result.analysis_type.component_type}: {result.status}")
        
        print(f"\nStarting direct processing...")
        
        # Process using direct processor
        processing_result = process_deep_analysis_direct(analysis_id)
        
        print(f"\nProcessing completed!")
        print(f"Status: {processing_result['status']}")
        print(f"Successful: {processing_result['successful_components']}")
        print(f"Failed: {processing_result['failed_components']}")
        print(f"Duration: {processing_result.get('duration_seconds', 0):.1f} seconds")
        
        print(f"\nComponent Results:")
        for component, success in processing_result['processing_results'].items():
            status = "SUCCESS" if success else "FAILED"
            print(f"  {component}: {status}")
        
        # Check final database state
        analysis_request.refresh_from_db()
        print(f"\nFinal database state:")
        print(f"  Main Status: {analysis_request.status}")
        print(f"  Overall Score: {analysis_request.overall_score}")
        
        completed_components = analysis_request.results.filter(status='completed').count()
        print(f"  Completed Components: {completed_components}/10")
        
        return True
        
    except Exception as e:
        print(f"Test failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = test_direct_processing()
    print(f"\nTest {'PASSED' if success else 'FAILED'}!")