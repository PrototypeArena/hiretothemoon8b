#!/usr/bin/env python3

import os
import sys
import django
import asyncio
from django.conf import settings

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hire_to_the_moon.settings')
django.setup()

from analysis.deep.parallel_processor import AsyncParallelDeepAnalysisProcessor
from analysis.models import AnalysisRequest, AnalysisType, AnalysisResult
from django.contrib.auth.models import User
from django.utils import timezone

async def test_deep_analysis():
    """Test Deep Analysis async processing"""
    
    print("=" * 60)
    print("DEEP ANALYSIS ASYNC TEST")
    print("=" * 60)
    
    try:
        # Create test user if doesn't exist
        user, created = User.objects.get_or_create(
            username='test_user',
            defaults={'email': 'test@example.com'}
        )
        print(f"✓ Test user: {user.username} ({'created' if created else 'exists'})")
        
        # Create test analysis request
        analysis_request = AnalysisRequest.objects.create(
            user=user,
            analysis_level='deep',
            perspective='employer',
            status='pending',
            job_description='A' * 1000,  # 1000 char job description
            resume_pdf_data=b'test_pdf_content',
            created_at=timezone.now()
        )
        print(f"✓ Analysis request created: {analysis_request.id}")
        
        # Create 10 analysis types if they don't exist
        component_types = [
            'profile', 'skills', 'experience', 'culture', 'performance',
            'education', 'salary', 'turnover', 'agility', 'alignment'
        ]
        
        for component_type in component_types:
            analysis_type, created = AnalysisType.objects.get_or_create(
                component_type=component_type,
                analysis_level='deep',
                defaults={
                    'display_name': component_type.title(),
                    'description': f'Deep {component_type} analysis',
                    'prompt_template': f'Analyze the {component_type}',
                    'is_active': True
                }
            )
            
            # Create analysis result
            analysis_result, created = AnalysisResult.objects.get_or_create(
                request=analysis_request,
                analysis_type=analysis_type,
                defaults={
                    'status': 'pending',
                    'result_data': {},
                    'created_at': timezone.now()
                }
            )
            
        print(f"✓ Created 10 analysis components")
        
        # Test async processing
        print("\n" + "=" * 40)
        print("TESTING ASYNC PROCESSING")
        print("=" * 40)
        
        processor = AsyncParallelDeepAnalysisProcessor()
        
        # This should NOT raise SynchronousOnlyOperation error
        result = await processor.async_process_deep_analysis_parallel(str(analysis_request.id))
        
        print(f"✓ Async processing completed!")
        print(f"  - Status: {result.get('status')}")
        print(f"  - Total components: {result.get('total_components')}")
        print(f"  - Successful: {result.get('successful_components')}")
        print(f"  - Failed: {result.get('failed_components')}")
        
        # Verify database state
        analysis_request.refresh_from_db()
        print(f"✓ Final analysis status: {analysis_request.status}")
        
        return True
        
    except Exception as e:
        print(f"❌ ERROR: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

async def main():
    """Main test function"""
    success = await test_deep_analysis()
    if success:
        print("\n🎉 ALL TESTS PASSED - Deep Analysis async errors FIXED!")
    else:
        print("\n💥 TESTS FAILED - Still has async errors")
    
    return success

if __name__ == '__main__':
    result = asyncio.run(main())
    sys.exit(0 if result else 1)