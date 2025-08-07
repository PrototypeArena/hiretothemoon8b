#!/usr/bin/env python3
"""
Check current status of the deep analysis.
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

def check_analysis():
    analysis_id = "f56aad12-4267-49ee-bfc5-a1d2b137b911"
    
    try:
        analysis_request = AnalysisRequest.objects.get(id=analysis_id)
        print(f"Analysis Status Check")
        print(f"=" * 30)
        print(f"ID: {analysis_id}")
        print(f"Status: {analysis_request.status}")
        print(f"Started: {analysis_request.started_at}")
        print(f"User: {analysis_request.user.email}")
        
        # Check component statuses
        results = analysis_request.results.all()
        print(f"\nComponent Status ({results.count()} total):")
        
        completed = 0
        failed = 0
        processing = 0
        pending = 0
        
        for result in results:
            status = result.status
            component = result.analysis_type.component_type
            
            if status == 'completed':
                completed += 1
                score = result.score if result.score else 'N/A'
                print(f"  {component}: COMPLETED (score: {score})")
            elif status == 'failed':
                failed += 1
                error = result.error_message[:50] if result.error_message else 'Unknown error'
                print(f"  {component}: FAILED ({error}...)")
            elif status == 'processing':
                processing += 1
                print(f"  {component}: PROCESSING")
            else:
                pending += 1
                print(f"  {component}: PENDING")
        
        print(f"\nSummary:")
        print(f"  Completed: {completed}")
        print(f"  Failed: {failed}")
        print(f"  Processing: {processing}")
        print(f"  Pending: {pending}")
        print(f"  Progress: {completed}/{results.count()} ({completed/results.count()*100:.1f}%)")
        
    except AnalysisRequest.DoesNotExist:
        print(f"Analysis {analysis_id} not found")

if __name__ == '__main__':
    check_analysis()