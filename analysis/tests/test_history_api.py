"""
Tests for the analysis history API endpoint.
"""

import uuid
import json
from datetime import timedelta
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from rest_framework.test import APIClient
from rest_framework import status
from django.contrib.auth import get_user_model

from analysis.models import AnalysisRequest, AnalysisType, AnalysisResult

User = get_user_model()


class AnalysisHistoryAPITests(TestCase):
    """
    Test case for the analysis history API endpoint.
    """
    
    def setUp(self):
        """
        Set up the test environment.
        """
        # Create test users with different profile types
        self.candidate_user = User.objects.create_user(
            email='candidate@test.com',
            password='testpassword123',
            profile_type='Candidate'
        )
        
        self.employer_user = User.objects.create_user(
            email='employer@test.com',
            password='testpassword123',
            profile_type='Employer'
        )
        
        self.premium_user = User.objects.create_user(
            email='premium@test.com',
            password='testpassword123',
            profile_type='Premium'
        )
        
        # Create analysis types
        self.essential_candidate_type = AnalysisType.objects.create(
            name='Essential Candidate Analysis',
            slug='essential-candidate',
            description='Basic analysis for candidates',
            component_type='profile',
            analysis_level='essential',
            perspective='candidate',
            is_active=True,
            credit_cost=1,
            prompt_template='candidate_essential_analysis_prompts/profile.py'
        )
        
        self.essential_employer_type = AnalysisType.objects.create(
            name='Essential Employer Analysis',
            slug='essential-employer',
            description='Basic analysis for employers',
            component_type='profile',
            analysis_level='essential',
            perspective='employer',
            is_active=True,
            credit_cost=1,
            prompt_template='employer_essential_analysis_prompts/profile.py'
        )
        
        # Create deep analysis types for the profile component
        self.deep_candidate_profile = AnalysisType.objects.create(
            name='Deep Candidate Profile',
            slug='deep-candidate-profile',
            description='Deep profile analysis for candidates',
            component_type='profile',
            analysis_level='deep',
            perspective='candidate',
            is_active=True,
            credit_cost=5,
            prompt_template='candidate_deep_analysis_prompts/profile.py'
        )
        
        self.deep_candidate_skills = AnalysisType.objects.create(
            name='Deep Candidate Skills',
            slug='deep-candidate-skills',
            description='Deep skills analysis for candidates',
            component_type='skills',
            analysis_level='deep',
            perspective='candidate',
            is_active=True,
            credit_cost=5,
            prompt_template='candidate_deep_analysis_prompts/skills.py'
        )
        
        # Create test analysis requests for each user
        
        # Create analyses for candidate user
        for i in range(5):
            # Create timestamp with increasing dates
            created_at = timezone.now() - timedelta(days=i)
            completed_at = created_at + timedelta(minutes=5) if i % 2 == 0 else None
            
            # Determine status based on whether it's completed
            status_value = 'completed' if completed_at else 'pending'
            
            # Create analysis request
            analysis = AnalysisRequest.objects.create(
                user=self.candidate_user,
                analysis_level='essential' if i % 2 == 0 else 'deep',
                perspective='candidate',
                status=status_value,
                resume_text=f'Test resume text {i}',
                job_description=f'Test job description {i}',
                credit_cost=1 if i % 2 == 0 else 5,
                created_at=created_at,
                started_at=created_at + timedelta(seconds=5) if status_value != 'pending' else None,
                completed_at=completed_at,
                overall_score=85.5 if status_value == 'completed' else None,
                summary='Test summary' if status_value == 'completed' else None
            )
            
            # Create result for the analysis
            analysis_type = self.essential_candidate_type if i % 2 == 0 else self.deep_candidate_profile
            AnalysisResult.objects.create(
                request=analysis,
                analysis_type=analysis_type,
                status=status_value,
                progress=1.0 if status_value == 'completed' else 0.0,
                score=85.5 if status_value == 'completed' else None,
                result_data={'test': 'data'} if status_value == 'completed' else {},
                created_at=created_at,
                started_at=created_at + timedelta(seconds=5) if status_value != 'pending' else None,
                completed_at=completed_at
            )
            
            # Create additional results for deep analyses
            if i % 2 != 0:
                AnalysisResult.objects.create(
                    request=analysis,
                    analysis_type=self.deep_candidate_skills,
                    status=status_value,
                    progress=1.0 if status_value == 'completed' else 0.0,
                    score=90.0 if status_value == 'completed' else None,
                    result_data={'test': 'skills data'} if status_value == 'completed' else {},
                    created_at=created_at,
                    started_at=created_at + timedelta(seconds=5) if status_value != 'pending' else None,
                    completed_at=completed_at
                )
        
        # Create analyses for employer user
        for i in range(3):
            created_at = timezone.now() - timedelta(days=i)
            completed_at = created_at + timedelta(minutes=5)
            
            analysis = AnalysisRequest.objects.create(
                user=self.employer_user,
                analysis_level='essential',
                perspective='employer',
                status='completed',
                resume_text=f'Test resume text {i}',
                job_description=f'Test job description {i}',
                credit_cost=1,
                created_at=created_at,
                started_at=created_at + timedelta(seconds=5),
                completed_at=completed_at,
                overall_score=75.0,
                summary='Test employer summary'
            )
            
            AnalysisResult.objects.create(
                request=analysis,
                analysis_type=self.essential_employer_type,
                status='completed',
                progress=1.0,
                score=75.0,
                result_data={'test': 'employer data'},
                created_at=created_at,
                started_at=created_at + timedelta(seconds=5),
                completed_at=completed_at
            )
        
        # Create analyses for premium user (both candidate and employer perspectives)
        for i in range(4):
            created_at = timezone.now() - timedelta(days=i)
            completed_at = created_at + timedelta(minutes=5)
            perspective = 'candidate' if i % 2 == 0 else 'employer'
            
            analysis = AnalysisRequest.objects.create(
                user=self.premium_user,
                analysis_level='deep',
                perspective=perspective,
                status='completed',
                resume_text=f'Test resume text {i}',
                job_description=f'Test job description {i}',
                credit_cost=5,
                created_at=created_at,
                started_at=created_at + timedelta(seconds=5),
                completed_at=completed_at,
                overall_score=95.0 - (i * 5),
                summary=f'Test premium {perspective} summary'
            )
            
            # Add appropriate results based on perspective
            analysis_type = self.deep_candidate_profile if perspective == 'candidate' else self.essential_employer_type
            
            AnalysisResult.objects.create(
                request=analysis,
                analysis_type=analysis_type,
                status='completed',
                progress=1.0,
                score=95.0 - (i * 5),
                result_data={'test': f'{perspective} data'},
                created_at=created_at,
                started_at=created_at + timedelta(seconds=5),
                completed_at=completed_at
            )
        
        # Set up API client
        self.client = APIClient()
        
        # API URL
        self.history_url = reverse('analysis:analysis-history')
    
    def test_history_list_candidate(self):
        """
        Test retrieving analysis history for a candidate user.
        """
        # Authenticate as candidate user
        self.client.force_authenticate(user=self.candidate_user)
        
        # Make the request
        response = self.client.get(self.history_url)
        
        # Assert response status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Assert the response contains the expected number of analyses
        self.assertEqual(response.data['count'], 5)
        
        # Assert analyses are for the candidate perspective only
        for analysis in response.data['results']:
            self.assertEqual(analysis['perspective'], 'candidate')
    
    def test_history_list_employer(self):
        """
        Test retrieving analysis history for an employer user.
        """
        # Authenticate as employer user
        self.client.force_authenticate(user=self.employer_user)
        
        # Make the request
        response = self.client.get(self.history_url)
        
        # Assert response status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Assert the response contains the expected number of analyses
        self.assertEqual(response.data['count'], 3)
        
        # Assert analyses are for the employer perspective only
        for analysis in response.data['results']:
            self.assertEqual(analysis['perspective'], 'employer')
    
    def test_history_list_premium(self):
        """
        Test retrieving analysis history for a premium user.
        """
        # Authenticate as premium user
        self.client.force_authenticate(user=self.premium_user)
        
        # Make the request
        response = self.client.get(self.history_url)
        
        # Assert response status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Assert the response contains the expected number of analyses
        self.assertEqual(response.data['count'], 4)
        
        # Assert analyses are for both perspectives
        perspectives = set(analysis['perspective'] for analysis in response.data['results'])
        self.assertEqual(perspectives, {'candidate', 'employer'})
    
    def test_filter_by_analysis_level(self):
        """
        Test filtering analysis history by analysis level.
        """
        # Authenticate as candidate user
        self.client.force_authenticate(user=self.candidate_user)
        
        # Make the request with analysis_level filter
        response = self.client.get(f"{self.history_url}?analysis_level=essential")
        
        # Assert response status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Assert the response contains only essential analyses
        for analysis in response.data['results']:
            self.assertEqual(analysis['analysis_level'], 'essential')
    
    def test_filter_by_status(self):
        """
        Test filtering analysis history by status.
        """
        # Authenticate as candidate user
        self.client.force_authenticate(user=self.candidate_user)
        
        # Make the request with status filter
        response = self.client.get(f"{self.history_url}?status=completed")
        
        # Assert response status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Assert the response contains only completed analyses
        for analysis in response.data['results']:
            self.assertEqual(analysis['status'], 'completed')
    
    def test_filter_by_date_range(self):
        """
        Test filtering analysis history by date range.
        """
        # Authenticate as candidate user
        self.client.force_authenticate(user=self.candidate_user)
        
        # Create date range filters
        today = timezone.now().date()
        yesterday = (timezone.now() - timedelta(days=1)).date()
        date_from = yesterday.isoformat()
        date_to = today.isoformat()
        
        # Make the request with date range filter
        response = self.client.get(f"{self.history_url}?date_from={date_from}&date_to={date_to}")
        
        # Assert response status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Assert the response contains analyses within the date range
        # (At least 2 analyses should be in this range)
        self.assertGreaterEqual(response.data['count'], 2)
    
    def test_sorting(self):
        """
        Test sorting analysis history.
        """
        # Authenticate as premium user
        self.client.force_authenticate(user=self.premium_user)
        
        # Test sorting by overall_score (descending)
        response = self.client.get(f"{self.history_url}?sort=-overall_score")
        
        # Assert response status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Assert the results are sorted by overall_score in descending order
        scores = [analysis['overall_score'] for analysis in response.data['results']]
        self.assertEqual(scores, sorted(scores, reverse=True))
        
        # Test sorting by created_at (ascending)
        response = self.client.get(f"{self.history_url}?sort=created_at")
        
        # Assert the results are sorted by created_at in ascending order
        dates = [analysis['created_at'] for analysis in response.data['results']]
        self.assertEqual(dates, sorted(dates))
    
    def test_pagination(self):
        """
        Test pagination of analysis history.
        """
        # Authenticate as candidate user
        self.client.force_authenticate(user=self.candidate_user)
        
        # Test with limit=2 and offset=0
        response = self.client.get(f"{self.history_url}?limit=2&offset=0")
        
        # Assert response status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Assert the response contains only 2 results
        self.assertEqual(len(response.data['results']), 2)
        
        # Assert the total count is still 5
        self.assertEqual(response.data['count'], 5)
        
        # Assert next page URL is present
        self.assertIsNotNone(response.data['next'])
        
        # Test with limit=2 and offset=2
        response = self.client.get(f"{self.history_url}?limit=2&offset=2")
        
        # Assert the response contains only 2 results
        self.assertEqual(len(response.data['results']), 2)
        
        # Assert both next and previous page URLs are present
        self.assertIsNotNone(response.data['next'])
        self.assertIsNotNone(response.data['previous'])
    
    def test_summary_information(self):
        """
        Test that summary information is included in the response.
        """
        # Authenticate as premium user
        self.client.force_authenticate(user=self.premium_user)
        
        # Make the request
        response = self.client.get(self.history_url)
        
        # Assert response status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Assert the response includes summary information
        for analysis in response.data['results']:
            self.assertIn('summary', analysis)
            self.assertIn('job_description_preview', analysis)
            self.assertIn('resume_preview', analysis)
            self.assertIn('progress_percentage', analysis)
            
            # For deep analyses with completed status, top_components should be present
            if analysis['analysis_level'] == 'deep' and analysis['status'] == 'completed':
                self.assertIsNotNone(analysis['top_components'])
    
    def test_authentication_required(self):
        """
        Test that authentication is required for accessing analysis history.
        """
        # Do not authenticate
        self.client.force_authenticate(user=None)
        
        # Make the request
        response = self.client.get(self.history_url)
        
        # Assert response status code is 401 Unauthorized
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)
    
    def test_complex_filtering(self):
        """
        Test complex filtering with multiple parameters.
        """
        # Authenticate as premium user
        self.client.force_authenticate(user=self.premium_user)
        
        # Create complex filter with multiple parameters
        today = timezone.now().date()
        date_from = (today - timedelta(days=2)).isoformat()
        
        url = f"{self.history_url}?analysis_level=deep&perspective=candidate&status=completed&date_from={date_from}&sort=-overall_score"
        
        # Make the request with complex filter
        response = self.client.get(url)
        
        # Assert response status code is 200 OK
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        
        # Assert the results match all filter criteria
        for analysis in response.data['results']:
            self.assertEqual(analysis['analysis_level'], 'deep')
            self.assertEqual(analysis['perspective'], 'candidate')
            self.assertEqual(analysis['status'], 'completed')
            created_date = analysis['created_at'].split('T')[0]
            self.assertGreaterEqual(created_date, date_from)