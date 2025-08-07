#!/usr/bin/env python3
"""
Test Claude 3.5 Haiku performance with deep analysis.
"""

import os
import sys
import django

# Add the project directory to Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hire_to_the_moon.settings')
django.setup()

from django.contrib.auth import get_user_model
from analysis.models import AnalysisRequest, AnalysisResult
from analysis.deep.service import DeepAnalysisService
import time

User = get_user_model()

def test_haiku_performance():
    """Test Claude 3.5 Haiku performance and cost comparison"""
    
    print(f"Testing Claude 3.5 Haiku Performance")
    print(f"=" * 50)
    
    try:
        # Get test user
        test_user = User.objects.get(email='feedback@prototypearena.ai')
        print(f"Test user: {test_user.email}")
        
        # Find an existing analysis with good PDF data to use as source
        source_analysis = AnalysisRequest.objects.filter(
            user=test_user,
            resume_pdf_data__isnull=False,
            job_description__isnull=False
        ).exclude(job_description='').first()
        
        if not source_analysis:
            print("No suitable source analysis found")
            return False
        
        print(f"Using source analysis: {source_analysis.id}")
        print(f"PDF data: {len(source_analysis.resume_pdf_data)} bytes")
        print(f"Job description: {len(source_analysis.job_description)} chars")
        
        # Create deep analysis service
        service = DeepAnalysisService()
        
        print(f"\nCreating new deep analysis request with Claude 3.5 Haiku...")
        
        # Create new deep analysis request
        analysis_request = service.create_deep_analysis_request(
            user=test_user,
            job_description=source_analysis.job_description,
            resume_id=str(source_analysis.id),  # Use existing as source
            credit_reservation_id=None
        )
        
        print(f"Created analysis request: {analysis_request.id}")
        print(f"Status: {analysis_request.status}")
        
        # Check components were created
        components = analysis_request.results.all()
        print(f"Components created: {components.count()}")
        
        print(f"\nStarting processing with Claude 3.5 Haiku...")
        start_time = time.time()
        
        # Process using the service's async method (which is now sync)
        task_id = service.process_deep_analysis_async(str(analysis_request.id))
        
        end_time = time.time()
        total_duration = end_time - start_time
        
        print(f"Processing completed with task ID: {task_id}")
        print(f"Total processing time: {total_duration:.1f} seconds")
        
        # Check final results
        analysis_request.refresh_from_db()
        print(f"\nFinal Results:")
        print(f"  Status: {analysis_request.status}")
        print(f"  Overall Score: {analysis_request.overall_score}")
        print(f"  Started: {analysis_request.started_at}")
        print(f"  Completed: {analysis_request.completed_at}")
        
        # Check component results
        completed = analysis_request.results.filter(status='completed').count()
        failed = analysis_request.results.filter(status='failed').count()
        
        print(f"  Components: {completed} completed, {failed} failed")
        print(f"  Success rate: {completed/10*100:.1f}%")
        
        # Performance analysis
        print(f"\nPerformance Analysis:")
        print(f"  Average time per component: {total_duration/10:.1f} seconds")
        print(f"  Total API calls: 10")
        
        # Cost estimation (approximate)
        estimated_input_tokens = 10 * 3000  # ~3K tokens per call (PDF + job desc + prompt)
        estimated_output_tokens = 10 * 1000  # ~1K tokens per response
        
        haiku_cost = (estimated_input_tokens / 1000000 * 0.80) + (estimated_output_tokens / 1000000 * 4.00)
        sonnet_cost = (estimated_input_tokens / 1000000 * 3.00) + (estimated_output_tokens / 1000000 * 15.00)
        
        print(f"\nCost Comparison (estimated):")
        print(f"  Claude 3.5 Haiku: ${haiku_cost:.4f}")
        print(f"  Claude 3.5 Sonnet: ${sonnet_cost:.4f}")
        print(f"  Savings: ${sonnet_cost - haiku_cost:.4f} ({(sonnet_cost - haiku_cost)/sonnet_cost*100:.1f}%)")
        
        # List component details
        print(f"\nComponent Details:")
        for result in analysis_request.results.all():
            status = result.status
            score = result.score if result.score else 'N/A'
            print(f"  {result.analysis_type.component_type}: {status} (score: {score})")
        
        # Success if most components completed
        success = completed >= 6  # At least 60% success rate
        
        print(f"\nTest {'PASSED' if success else 'FAILED'} - {completed}/10 components completed")
        return success
        
    except Exception as e:
        print(f"Test failed: {str(e)}")
        import traceback
        traceback.print_exc()
        return False

if __name__ == '__main__':
    success = test_haiku_performance()
    print(f"\nOverall test result: {'SUCCESS' if success else 'FAILURE'}")
    print(f"\nClaude 3.5 Haiku is {'READY' if success else 'NOT READY'} for production use!")