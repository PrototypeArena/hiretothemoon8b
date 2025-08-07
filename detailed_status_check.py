#!/usr/bin/env python3
"""
Detailed status check with timestamps and error messages.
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

def detailed_check():
    analysis_id = "f56aad12-4267-49ee-bfc5-a1d2b137b911"
    
    try:
        analysis_request = AnalysisRequest.objects.get(id=analysis_id)
        print(f"Detailed Analysis Status")
        print(f"=" * 40)
        print(f"ID: {analysis_id}")
        print(f"Main Status: {analysis_request.status}")
        print(f"Created: {analysis_request.created_at}")
        print(f"Started: {analysis_request.started_at}")
        print(f"Completed: {analysis_request.completed_at}")
        print(f"Task ID: {analysis_request.task_id}")
        print(f"User: {analysis_request.user.email}")
        
        if analysis_request.error_message:
            print(f"Main Error: {analysis_request.error_message}")
        
        # Check component statuses with full details
        results = analysis_request.results.all().order_by('analysis_type__component_type')
        print(f"\nDetailed Component Status ({results.count()} total):")
        
        for result in results:
            print(f"\n{result.analysis_type.component_type.upper()}")
            print(f"  Status: {result.status}")
            print(f"  Created: {result.created_at}")
            print(f"  Started: {result.started_at}")
            print(f"  Completed: {result.completed_at}")
            
            if result.score:
                print(f"  Score: {result.score}")
            
            if result.error_message:
                print(f"  Error: {result.error_message}")
            
            if result.result_data:
                # Show just the first 100 chars of result data
                result_preview = str(result.result_data)[:100]
                print(f"  Result Preview: {result_preview}...")
        
    except AnalysisRequest.DoesNotExist:
        print(f"Analysis {analysis_id} not found")

if __name__ == '__main__':
    detailed_check()