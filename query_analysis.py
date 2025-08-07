#!/usr/bin/env python3
"""
Quick script to query analysis results from the database.
Usage: python query_analysis.py [request_id]
"""

import os
import sys
import django

# Setup Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hiretothemoonbackend.settings')
django.setup()

from analysis.models import AnalysisRequest, AnalysisResult, AnalysisType
import json

def show_analysis_results(request_id=None):
    """Show analysis results for a specific request or the latest request."""
    
    if request_id:
        print(f"🔍 Querying analysis results for request ID: {request_id}")
        try:
            analysis_request = AnalysisRequest.objects.get(id=request_id)
        except AnalysisRequest.DoesNotExist:
            print(f"❌ No analysis request found with ID: {request_id}")
            return
    else:
        print("🔍 Querying the most recent analysis request...")
        analysis_request = AnalysisRequest.objects.order_by('-created_at').first()
        if not analysis_request:
            print("❌ No analysis requests found in the database")
            return
    
    print(f"📋 Analysis Request Details:")
    print(f"   ID: {analysis_request.id}")
    print(f"   Status: {analysis_request.status}")
    print(f"   Created: {analysis_request.created_at}")
    print(f"   Completed: {analysis_request.completed_at}")
    print(f"   Overall Score: {analysis_request.overall_score}")
    print(f"   Resume Length: {len(analysis_request.resume_text) if analysis_request.resume_text else 0} chars")
    print(f"   Job Description Length: {len(analysis_request.job_description) if analysis_request.job_description else 0} chars")
    print()
    
    # Get all analysis results for this request
    results = AnalysisResult.objects.filter(request=analysis_request).select_related('analysis_type').order_by('analysis_type__component_type')
    
    print(f"📊 Analysis Components ({results.count()} total):")
    print("-" * 80)
    
    skills_result = None
    
    for result in results:
        component_type = result.analysis_type.component_type
        status_emoji = "✅" if result.status == "completed" else "❌" if result.status == "failed" else "⏳"
        
        print(f"{status_emoji} {component_type.upper()}")
        print(f"   UUID: {result.id}")
        print(f"   Status: {result.status}")
        print(f"   Score: {result.score}")
        print(f"   Started: {result.started_at}")
        print(f"   Completed: {result.completed_at}")
        
        if result.result_data:
            if isinstance(result.result_data, dict):
                data_size = len(str(result.result_data))
                print(f"   Result Data: {data_size:,} chars (dict)")
                
                # Show structure for skills analysis
                if component_type == "skills" and result.status == "completed":
                    skills_result = result
                    if 'overall_score' in result.result_data:
                        print(f"   Overall Score: {result.result_data.get('overall_score')}")
                    if 'all_sets' in result.result_data:
                        sets = result.result_data.get('all_sets', [])
                        print(f"   Skill Sets: {len(sets)}")
                        for i, skill_set in enumerate(sets[:3]):  # Show first 3 sets
                            set_name = skill_set.get('set_name', 'Unknown')
                            set_score = skill_set.get('set_score', 'N/A')
                            factors_count = len(skill_set.get('factors', []))
                            print(f"     Set {i+1}: {set_name} (Score: {set_score}, Factors: {factors_count})")
                        if len(sets) > 3:
                            print(f"     ... and {len(sets) - 3} more sets")
                            
            elif isinstance(result.result_data, list):
                print(f"   Result Data: {len(result.result_data)} items (list)")
            else:
                print(f"   Result Data: {type(result.result_data)} type")
        else:
            print(f"   Result Data: None")
        
        if result.error_message:
            print(f"   Error: {result.error_message}")
        
        print()
    
    # Show detailed skills analysis if available
    if skills_result and skills_result.status == "completed":
        print("🎯 DETAILED SKILLS ANALYSIS:")
        print("=" * 80)
        
        try:
            skills_data = skills_result.result_data
            if isinstance(skills_data, dict) and 'all_sets' in skills_data:
                print(f"Overall Skills Score: {skills_data.get('overall_score', 'N/A')}")
                print()
                
                for i, skill_set in enumerate(skills_data['all_sets'], 1):
                    print(f"Skill Set {i}: {skill_set.get('set_name', 'Unknown')}")
                    print(f"  Score: {skill_set.get('set_score', 'N/A')}")
                    print(f"  Weight: {skill_set.get('set_weight', 'N/A')}")
                    
                    factors = skill_set.get('factors', [])
                    print(f"  Factors ({len(factors)}):")
                    
                    for j, factor in enumerate(factors, 1):
                        factor_name = factor.get('factor_name', 'Unknown')
                        required_score = factor.get('required_score', 'N/A')
                        candidate_score = factor.get('candidate_score', 'N/A')
                        print(f"    {j}. {factor_name}")
                        print(f"       Required: {required_score}, Candidate: {candidate_score}")
                    print()
            else:
                print("❌ Skills data structure is not as expected")
                print(f"Data type: {type(skills_data)}")
                if isinstance(skills_data, dict):
                    print(f"Keys: {list(skills_data.keys())}")
                    
        except Exception as e:
            print(f"❌ Error parsing skills analysis: {str(e)}")

def main():
    """Main function to handle command line arguments."""
    if len(sys.argv) > 1:
        request_id = sys.argv[1]
        show_analysis_results(request_id)
    else:
        show_analysis_results()

if __name__ == "__main__":
    main()