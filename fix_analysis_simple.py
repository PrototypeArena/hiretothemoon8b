#!/usr/bin/env python3
"""
Simple fix for stuck deep analysis - no emojis to avoid encoding issues.
"""

import os
import sys
import django
from datetime import datetime, timedelta
import argparse

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hire_to_the_moon.settings')
django.setup()

from django.contrib.auth import get_user_model
from django.db import transaction
from django.utils import timezone
from analysis.models import AnalysisRequest, AnalysisResult, AnalysisType
from analysis.deep.orchestrator import DeepAnalysisOrchestrator
from analysis.deep.service import DeepAnalysisService

User = get_user_model()

def diagnose_analysis(analysis_id):
    """Diagnose why an analysis is stuck"""
    print(f"Diagnosing analysis: {analysis_id}")
    
    try:
        analysis_request = AnalysisRequest.objects.get(id=analysis_id)
        print(f"Found analysis request")
        print(f"   Status: {analysis_request.status}")
        print(f"   Created: {analysis_request.created_at}")
        print(f"   Started: {analysis_request.started_at}")
        print(f"   Task ID: {analysis_request.task_id}")
        print(f"   User: {analysis_request.user.email}")
        
        # Check analysis results
        results = analysis_request.results.all()
        print(f"   Total components: {results.count()}")
        
        for result in results:
            print(f"   - {result.analysis_type.component_type}: {result.status}")
            if result.error_message:
                print(f"     Error: {result.error_message}")
        
        # Check if PDF data exists
        if analysis_request.resume_pdf_data:
            print(f"   PDF data: {len(analysis_request.resume_pdf_data)} bytes")
        else:
            print(f"   NO PDF data found!")
        
        if analysis_request.job_description:
            print(f"   Job description: {len(analysis_request.job_description)} chars")
        else:
            print(f"   NO job description found!")
        
        return analysis_request
        
    except AnalysisRequest.DoesNotExist:
        print(f"Analysis {analysis_id} not found")
        return None

def fix_analysis(analysis_request):
    """Fix a stuck analysis by reprocessing it"""
    print(f"Fixing analysis: {analysis_request.id}")
    
    try:
        with transaction.atomic():
            # Reset status and clear error messages
            analysis_request.status = 'processing'
            analysis_request.started_at = timezone.now()
            analysis_request.error_message = None
            analysis_request.save()
            
            # Reset all analysis results
            analysis_request.results.update(
                status='pending',
                error_message=None,
                started_at=None,
                completed_at=None
            )
            
            print(f"   Reset analysis and component statuses")
            
            # Use direct orchestrator processing (bypass Celery)
            orchestrator = DeepAnalysisOrchestrator()
            
            print(f"   Starting orchestrator processing...")
            processing_results = orchestrator.process_all_analyses(str(analysis_request.id))
            
            print(f"   Processing results:")
            for component, success in processing_results.items():
                status = "OK" if success else "FAILED"
                print(f"     {status} {component}")
            
            # Check final status
            analysis_request.refresh_from_db()
            print(f"   Final status: {analysis_request.status}")
            
            return True
            
    except Exception as e:
        print(f"Error fixing analysis: {str(e)}")
        # Mark as failed
        analysis_request.status = 'failed'
        analysis_request.error_message = str(e)
        analysis_request.completed_at = timezone.now()
        analysis_request.save()
        return False

def main():
    analysis_id = "f56aad12-4267-49ee-bfc5-a1d2b137b911"
    print(f"Deep Analysis Diagnostic Tool")
    print(f"=" * 40)
    
    analysis = diagnose_analysis(analysis_id)
    
    if analysis:
        print(f"\nDo you want to fix this analysis? (y/N): ", end="")
        response = input()
        if response.lower() == 'y':
            success = fix_analysis(analysis)
            if success:
                print("Analysis fix completed!")
            else:
                print("Analysis fix failed!")
        else:
            print("Fix cancelled.")
    else:
        print("Analysis not found!")

if __name__ == '__main__':
    main()