#!/usr/bin/env python3
"""
Automatic fix for stuck deep analysis - directly processes without user input.
"""

import os
import sys
import django
from datetime import datetime, timedelta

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

User = get_user_model()

def fix_stuck_analysis():
    """Fix the specific stuck analysis"""
    analysis_id = "f56aad12-4267-49ee-bfc5-a1d2b137b911"
    
    print(f"Deep Analysis Auto-Fix Tool")
    print(f"=" * 40)
    print(f"Fixing analysis: {analysis_id}")
    
    try:
        analysis_request = AnalysisRequest.objects.get(id=analysis_id)
        print(f"Found analysis request for user: {analysis_request.user.email}")
        print(f"Current status: {analysis_request.status}")
        print(f"Started: {analysis_request.started_at}")
        
        # Check current component states
        results = analysis_request.results.all()
        print(f"Components: {results.count()}")
        for result in results:
            print(f"  - {result.analysis_type.component_type}: {result.status}")
        
        with transaction.atomic():
            # Reset status
            analysis_request.status = 'processing'
            analysis_request.started_at = timezone.now()
            analysis_request.error_message = None
            analysis_request.save()
            
            # Reset all component results
            analysis_request.results.update(
                status='pending',
                error_message=None,
                started_at=None,
                completed_at=None
            )
            
            print(f"Reset all component statuses to pending")
            
            # Use direct orchestrator processing
            orchestrator = DeepAnalysisOrchestrator()
            
            print(f"Starting direct orchestrator processing...")
            processing_results = orchestrator.process_all_analyses(str(analysis_request.id))
            
            print(f"Processing completed!")
            print(f"Results:")
            
            successful_count = 0
            for component, success in processing_results.items():
                status = "SUCCESS" if success else "FAILED"
                print(f"  {component}: {status}")
                if success:
                    successful_count += 1
            
            # Check final status
            analysis_request.refresh_from_db()
            print(f"Final analysis status: {analysis_request.status}")
            print(f"Successful components: {successful_count}/{len(processing_results)}")
            
            return successful_count > 0
            
    except AnalysisRequest.DoesNotExist:
        print(f"Analysis {analysis_id} not found")
        return False
    except Exception as e:
        print(f"Error during fix: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = fix_stuck_analysis()
    if success:
        print("Analysis fix completed successfully!")
    else:
        print("Analysis fix failed!")