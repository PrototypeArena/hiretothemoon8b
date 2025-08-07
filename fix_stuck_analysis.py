#!/usr/bin/env python3
"""
Fix stuck deep analysis and implement comprehensive solution.
This script diagnoses and fixes stuck analyses, then ensures the system works properly.

Usage:
    python fix_stuck_analysis.py --analysis-id f56aad12-4267-49ee-bfc5-a1d2b137b911
    python fix_stuck_analysis.py --fix-all-stuck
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
    print(f"🔍 Diagnosing analysis: {analysis_id}")
    
    try:
        analysis_request = AnalysisRequest.objects.get(id=analysis_id)
        print(f"✅ Found analysis request")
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
            print(f"   ❌ No PDF data found!")
        
        if analysis_request.job_description:
            print(f"   Job description: {len(analysis_request.job_description)} chars")
        else:
            print(f"   ❌ No job description found!")
        
        return analysis_request
        
    except AnalysisRequest.DoesNotExist:
        print(f"❌ Analysis {analysis_id} not found")
        return None

def fix_analysis(analysis_request):
    """Fix a stuck analysis by reprocessing it"""
    print(f"🔧 Fixing analysis: {analysis_request.id}")
    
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
            
            print(f"   ✅ Reset analysis and component statuses")
            
            # Use direct orchestrator processing (bypass Celery)
            orchestrator = DeepAnalysisOrchestrator()
            
            print(f"   🚀 Starting orchestrator processing...")
            processing_results = orchestrator.process_all_analyses(str(analysis_request.id))
            
            print(f"   📊 Processing results:")
            for component, success in processing_results.items():
                status = "✅" if success else "❌"
                print(f"     {status} {component}")
            
            # Check final status
            analysis_request.refresh_from_db()
            print(f"   🎯 Final status: {analysis_request.status}")
            
            return True
            
    except Exception as e:
        print(f"❌ Error fixing analysis: {str(e)}")
        # Mark as failed
        analysis_request.status = 'failed'
        analysis_request.error_message = str(e)
        analysis_request.completed_at = timezone.now()
        analysis_request.save()
        return False

def fix_all_stuck_analyses():
    """Find and fix all stuck analyses"""
    print(f"🔍 Finding all stuck analyses...")
    
    # Find analyses stuck in processing for more than 30 minutes
    cutoff_time = timezone.now() - timedelta(minutes=30)
    
    stuck_analyses = AnalysisRequest.objects.filter(
        analysis_level='deep',
        status='processing',
        started_at__lt=cutoff_time
    )
    
    print(f"   Found {stuck_analyses.count()} stuck analyses")
    
    fixed_count = 0
    for analysis in stuck_analyses:
        print(f"\n📋 Processing stuck analysis: {analysis.id}")
        print(f"   User: {analysis.user.email}")
        print(f"   Stuck since: {analysis.started_at}")
        
        if fix_analysis(analysis):
            fixed_count += 1
    
    print(f"\n✅ Fixed {fixed_count}/{stuck_analyses.count()} analyses")

def create_test_analysis():
    """Create a test analysis to verify the system works"""
    print(f"🧪 Creating test analysis...")
    
    # Find a user with existing data
    test_user = User.objects.filter(
        analysis_requests__analysis_level='essential',
        analysis_requests__resume_pdf_data__isnull=False
    ).first()
    
    if not test_user:
        print(f"❌ No suitable test user found")
        return False
    
    # Find an existing analysis with PDF data
    source_analysis = test_user.analysis_requests.filter(
        resume_pdf_data__isnull=False
    ).first()
    
    if not source_analysis:
        print(f"❌ No source analysis with PDF data found")
        return False
    
    print(f"   Using test user: {test_user.email}")
    print(f"   Source analysis: {source_analysis.id}")
    
    try:
        service = DeepAnalysisService()
        
        # Create test analysis
        analysis_request = service.create_deep_analysis_request(
            user=test_user,
            job_description=source_analysis.job_description,
            resume_id=str(source_analysis.id),  # Use existing analysis as source
            credit_reservation_id=None
        )
        
        print(f"   ✅ Created test analysis: {analysis_request.id}")
        
        # Process immediately
        orchestrator = DeepAnalysisOrchestrator()
        processing_results = orchestrator.process_all_analyses(str(analysis_request.id))
        
        successful_components = sum(1 for success in processing_results.values() if success)
        total_components = len(processing_results)
        
        print(f"   📊 Results: {successful_components}/{total_components} components successful")
        
        if successful_components > 0:
            print(f"   ✅ Test analysis working!")
            return True
        else:
            print(f"   ❌ Test analysis failed")
            return False
            
    except Exception as e:
        print(f"❌ Error creating test analysis: {str(e)}")
        return False

def ensure_analysis_types_exist():
    """Ensure all required deep analysis types exist"""
    print(f"🔍 Checking deep analysis types...")
    
    required_components = [
        'profile', 'skills', 'experience', 'culture', 'performance', 
        'education', 'salary', 'turnover', 'agility', 'alignment'
    ]
    
    existing_types = AnalysisType.objects.filter(
        analysis_level='deep',
        perspective='employer'
    ).values_list('component_type', flat=True)
    
    missing_types = set(required_components) - set(existing_types)
    
    if missing_types:
        print(f"   ❌ Missing analysis types: {missing_types}")
        print(f"   Creating missing types...")
        
        for component in missing_types:
            AnalysisType.objects.create(
                name=f"Deep {component.title()} Analysis",
                slug=f"deep-{component}-employer",
                description=f"Deep analysis of {component} for employer perspective",
                component_type=component,
                analysis_level='deep',
                perspective='employer',
                is_active=True,
                credit_cost=10,
                prompt_template=f"employer_{component}_prompt.py"
            )
        
        print(f"   ✅ Created {len(missing_types)} missing analysis types")
    else:
        print(f"   ✅ All {len(required_components)} analysis types exist")

def main():
    parser = argparse.ArgumentParser(description='Fix stuck deep analysis')
    parser.add_argument('--analysis-id', help='Specific analysis ID to fix')
    parser.add_argument('--fix-all-stuck', action='store_true', help='Fix all stuck analyses')
    parser.add_argument('--test', action='store_true', help='Create and run test analysis')
    parser.add_argument('--check-types', action='store_true', help='Check analysis types')
    
    args = parser.parse_args()
    
    print(f"🚀 Deep Analysis Diagnostic and Fix Tool")
    print(f"{'='*50}")
    
    if args.check_types:
        ensure_analysis_types_exist()
    
    if args.analysis_id:
        analysis = diagnose_analysis(args.analysis_id)
        if analysis:
            response = input(f"\nFix this analysis? (y/N): ")
            if response.lower() == 'y':
                fix_analysis(analysis)
    
    elif args.fix_all_stuck:
        fix_all_stuck_analyses()
    
    elif args.test:
        create_test_analysis()
    
    else:
        # Default: diagnose the specific stuck analysis
        stuck_id = "f56aad12-4267-49ee-bfc5-a1d2b137b911"
        print(f"🎯 Diagnosing known stuck analysis: {stuck_id}")
        analysis = diagnose_analysis(stuck_id)
        
        if analysis:
            print(f"\n🔧 Options:")
            print(f"   1. Fix this specific analysis")
            print(f"   2. Fix all stuck analyses")
            print(f"   3. Create test analysis")
            print(f"   4. Just exit")
            
            choice = input(f"\nSelect option (1-4): ")
            
            if choice == "1":
                fix_analysis(analysis)
            elif choice == "2":
                fix_all_stuck_analyses()
            elif choice == "3":
                create_test_analysis()
    
    print(f"\n🎉 Done!")

if __name__ == '__main__':
    main()