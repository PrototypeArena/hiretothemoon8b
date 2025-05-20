"""
Tests for deep analysis functionality.

This module contains tests for the deep analysis workflow, including component
analysis, prompt template loading, and result finalization.
"""

import uuid
import pytest
from unittest.mock import patch, Mock, MagicMock
from django.test import TestCase, override_settings
from django.contrib.auth import get_user_model
from django.utils import timezone

from analysis.models import AnalysisRequest, AnalysisResult, AnalysisType
from analysis.tasks.deep_analysis import process_deep_analysis, process_component_analysis, finalize_analysis
from analysis.services.prompt_loader import PromptLoader
from analysis.services.gemini_client import GeminiClient

User = get_user_model()


class DeepAnalysisTestCase(TestCase):
    """Tests for deep analysis functionality."""
    
    def setUp(self):
        """Set up test data."""
        # Create test user
        self.user = User.objects.create_user(
            email="testuser@example.com",
            password="testpassword",
            profile_type="Premium"
        )
        
        # Create analysis types
        self.analysis_types = {}
        component_types = [
            'profile', 'skills', 'experience', 'culture', 'performance',
            'education', 'salary', 'turnover', 'agility', 'alignment'
        ]
        
        for component_type in component_types:
            self.analysis_types[f'candidate_{component_type}'] = AnalysisType.objects.create(
                name=f"Candidate {component_type.title()}",
                slug=f"candidate-{component_type}",
                description=f"Candidate {component_type} analysis",
                component_type=component_type,
                analysis_level="deep",
                perspective="candidate",
                is_active=True,
                credit_cost=5,
                prompt_template=f"candidate_{component_type}_prompt.py"
            )
            
            self.analysis_types[f'employer_{component_type}'] = AnalysisType.objects.create(
                name=f"Employer {component_type.title()}",
                slug=f"employer-{component_type}",
                description=f"Employer {component_type} analysis",
                component_type=component_type,
                analysis_level="deep",
                perspective="employer",
                is_active=True,
                credit_cost=5,
                prompt_template=f"employer_{component_type}_prompt.py"
            )
        
        # Create a test analysis request
        self.analysis_request = AnalysisRequest.objects.create(
            user=self.user,
            analysis_level="deep",
            perspective="candidate",
            status="pending",
            resume_text="Test resume content with experience and skills.",
            job_description="Test job description looking for Python developer with 5 years experience.",
            credit_cost=5,
            credit_reservation=uuid.uuid4()
        )

    @patch('analysis.tasks.deep_analysis.process_component_analysis')
    @patch('analysis.tasks.deep_analysis.finalize_analysis')
    def test_process_deep_analysis(self, mock_finalize, mock_process_component):
        """Test the deep analysis coordinator task."""
        # Create result records for all component types
        for component_type in self.analysis_types:
            if component_type.startswith('candidate_'):
                AnalysisResult.objects.create(
                    request=self.analysis_request,
                    analysis_type=self.analysis_types[component_type],
                    status="pending"
                )
        
        # Setup mocks
        mock_process_component.delay.return_value = Mock(id="task_id")
        mock_finalize.delay.return_value = Mock(id="finalize_task_id")
        
        # Run the deep analysis task
        result = process_deep_analysis(str(self.analysis_request.id))
        
        # Verify it was processed correctly
        self.assertTrue(result['success'])
        self.assertEqual(len(result['component_tasks']), 10)  # 10 components for candidate
        self.assertEqual(result['finalize_task'], "finalize_task_id")
        
        # Verify analysis status was updated
        self.analysis_request.refresh_from_db()
        self.assertEqual(self.analysis_request.status, "processing")
        
        # Verify task was called for each component
        self.assertEqual(mock_process_component.delay.call_count, 10)

    @patch('analysis.services.prompt_loader.PromptLoader.load_prompt')
    @patch('analysis.services.gemini_client.GeminiClient.analyze_component')
    def test_process_component_analysis(self, mock_analyze_component, mock_load_prompt):
        """Test the component analysis task."""
        # Create a test result
        component_type = 'skills'
        analysis_type = self.analysis_types[f'candidate_{component_type}']
        result = AnalysisResult.objects.create(
            request=self.analysis_request,
            analysis_type=analysis_type,
            status="pending"
        )
        
        # Setup mocks
        mock_load_prompt.return_value = "Test prompt template"
        mock_analyze_component.return_value = {
            "result": [
                {
                    "overall_score": 75,
                    "overall_score_reasoning": {
                        "relevance": "Relevant skills",
                        "concerns": "Some concerns",
                        "impact": "Positive impact"
                    },
                    "all_sets": [
                        {
                            "set_name": "Technical Skills",
                            "set_score": 80,
                            "set_weight": 0.4,
                            "factors": [
                                {
                                    "factor_name": "Python",
                                    "required_score": 85,
                                    "candidate_score": 75,
                                    "score_reasoning": "Good knowledge",
                                    "interview_questions": ["Q1", "Q2", "Q3"],
                                    "tips": ["Tip1", "Tip2", "Tip3", "Tip4", "Tip5"],
                                    "fact_check": {
                                        "job_evidence": "Required in job",
                                        "resume_evidence": "Listed in resume",
                                        "score_justification": "Score is justified",
                                        "hidden_insights": "Some insights",
                                        "strategic_value": "High value"
                                    }
                                }
                            ]
                        }
                    ]
                }
            ],
            "token_count": 1500,
            "processing_time": 3.5
        }
        
        # Run the component analysis task
        result_dict = process_component_analysis(
            str(self.analysis_request.id),
            str(result.id),
            component_type
        )
        
        # Verify mocks were called correctly
        mock_load_prompt.assert_called_once_with(
            component_type=component_type,
            perspective='candidate',
            analysis_level='deep'
        )
        
        mock_analyze_component.assert_called_once()
        
        # Verify result was updated correctly
        result.refresh_from_db()
        self.assertEqual(result.status, "completed")
        self.assertEqual(result.progress, 1.0)
        self.assertEqual(result.score, 75)
        self.assertEqual(result.token_count, 1500)
        self.assertEqual(result.processing_time, 3.5)
        
        # Verify task result
        self.assertTrue(result_dict['success'])
        self.assertEqual(result_dict['component'], component_type)
        self.assertEqual(result_dict['score'], 75)

    @patch('analysis.tasks.base.AnalysisTask.consume_credit_reservation')
    def test_finalize_analysis_completed(self, mock_consume_credits):
        """Test finalization when all components are complete."""
        # Create and complete all component results
        for component_type in self.analysis_types:
            if component_type.startswith('candidate_'):
                AnalysisResult.objects.create(
                    request=self.analysis_request,
                    analysis_type=self.analysis_types[component_type],
                    status="completed",
                    progress=1.0,
                    score=75,
                    started_at=timezone.now() - timezone.timedelta(minutes=1),
                    completed_at=timezone.now(),
                    token_count=1500,
                    processing_time=3.5,
                    result_data={"test": "data"}
                )
        
        # Run the finalize task
        result = finalize_analysis(str(self.analysis_request.id))
        
        # Verify analysis was completed
        self.analysis_request.refresh_from_db()
        self.assertEqual(self.analysis_request.status, "completed")
        self.assertIsNotNone(self.analysis_request.completed_at)
        self.assertIsNotNone(self.analysis_request.overall_score)
        self.assertIsNotNone(self.analysis_request.summary)
        
        # Verify credit consumption was called
        mock_consume_credits.assert_called_once_with(self.analysis_request)
        
        # Verify task result
        self.assertTrue(result['success'])
        self.assertEqual(result['status'], "completed")

    @patch('analysis.tasks.deep_analysis.finalize_analysis.apply_async')
    def test_finalize_analysis_in_progress(self, mock_apply_async):
        """Test finalization when components are still in progress."""
        # Create a mix of completed and pending results
        for i, component_type in enumerate(self.analysis_types):
            if component_type.startswith('candidate_'):
                if i < 5:  # First 5 complete, rest pending
                    AnalysisResult.objects.create(
                        request=self.analysis_request,
                        analysis_type=self.analysis_types[component_type],
                        status="completed",
                        progress=1.0,
                        score=75
                    )
                else:
                    AnalysisResult.objects.create(
                        request=self.analysis_request,
                        analysis_type=self.analysis_types[component_type],
                        status="pending",
                        progress=0.0
                    )
        
        # Run the finalize task
        result = finalize_analysis(str(self.analysis_request.id))
        
        # Verify analysis is still in progress
        self.analysis_request.refresh_from_db()
        self.assertEqual(self.analysis_request.status, "processing")
        
        # Verify task was rescheduled
        mock_apply_async.assert_called_once()
        
        # Verify task result
        self.assertTrue(result['success'])
        self.assertEqual(result['status'], "in_progress")
        self.assertEqual(result['completed'], 5)
        self.assertEqual(result['total'], 10)

    @patch('analysis.tasks.base.AnalysisTask.refund_credit_reservation')
    def test_finalize_analysis_failed(self, mock_refund_credits):
        """Test finalization when all components failed."""
        # Create failed results for all components
        for component_type in self.analysis_types:
            if component_type.startswith('candidate_'):
                AnalysisResult.objects.create(
                    request=self.analysis_request,
                    analysis_type=self.analysis_types[component_type],
                    status="failed",
                    progress=0.5,
                    error_message="Test error"
                )
        
        # Run the finalize task
        result = finalize_analysis(str(self.analysis_request.id))
        
        # Verify analysis was marked as failed
        self.analysis_request.refresh_from_db()
        self.assertEqual(self.analysis_request.status, "failed")
        self.assertIsNotNone(self.analysis_request.completed_at)
        self.assertIsNotNone(self.analysis_request.error_message)
        
        # Verify credit refund was called
        mock_refund_credits.assert_called_once_with(self.analysis_request)
        
        # Verify task result
        self.assertFalse(result['success'])
        self.assertEqual(result['status'], "failed")


class PromptLoaderTestCase(TestCase):
    """Tests for the prompt template loader."""
    
    @patch('importlib.util.spec_from_file_location')
    @patch('importlib.util.module_from_spec')
    @patch('os.path.exists')
    def test_load_prompt(self, mock_exists, mock_module_from_spec, mock_spec_from_file):
        """Test loading prompt templates."""
        # Setup mocks
        mock_exists.return_value = True
        
        mock_spec = Mock()
        mock_spec_from_file.return_value = mock_spec
        
        mock_module = Mock()
        mock_module.skills_analysis = "Test prompt template"
        mock_module_from_spec.return_value = mock_module
        
        # Call the loader
        prompt = PromptLoader.load_prompt(
            component_type='skills',
            perspective='candidate',
            analysis_level='deep'
        )
        
        # Verify the result
        self.assertEqual(prompt, "Test prompt template")
        
        # Verify that caching works
        PromptLoader.load_prompt(
            component_type='skills',
            perspective='candidate',
            analysis_level='deep'
        )
        
        # The mock should only be called once due to caching
        mock_exists.assert_called_once()


class GeminiClientTestCase(TestCase):
    """Tests for the Gemini API client."""
    
    @patch('google.generativeai.GenerativeModel')
    def test_analyze_component(self, mock_generative_model):
        """Test analyzing a component with the Gemini API."""
        # Setup mock
        mock_model = Mock()
        mock_generative_model.return_value = mock_model
        
        mock_response = Mock()
        mock_response.candidates = [Mock()]
        mock_response.candidates[0].content = Mock()
        mock_response.candidates[0].content.parts = [Mock()]
        mock_response.candidates[0].content.parts[0].function_call = Mock()
        mock_response.candidates[0].content.parts[0].function_call.args = [
            {
                "overall_score": 75,
                "overall_score_reasoning": {
                    "relevance": "Relevant skills",
                    "concerns": "Some concerns",
                    "impact": "Positive impact"
                },
                "all_sets": []
            }
        ]
        mock_response.usage_metadata = Mock()
        mock_response.usage_metadata.total_token_count = 1500
        
        mock_model.generate_content.return_value = mock_response
        
        # Create client and call method
        client = GeminiClient()
        result = client.analyze_component(
            text="Test resume and job description",
            perspective="candidate",
            component_type="skills",
            prompt_template="Test prompt template"
        )
        
        # Verify the model was called correctly
        mock_model.generate_content.assert_called_once()
        
        # Verify the result structure
        self.assertIn('result', result)
        self.assertIn('token_count', result)
        self.assertIn('processing_time', result)
        self.assertEqual(result['token_count'], 1500)
        
    def test_validate_response(self):
        """Test response validation for different component types."""
        client = GeminiClient()
        
        # Test valid profile response
        valid_profile = [
            {
                "candidate_name": "John Doe",
                "job_title": "Python Developer",
                "company_name": "Test Company",
                "strengths": [],
                "improvement_areas": [],
                "core_competencies": [],
                "preparation_requirements": [],
                "interview_strategy": []
            }
        ]
        self.assertTrue(client.validate_response(valid_profile, "candidate", "profile"))
        
        # Test invalid profile response (missing required field)
        invalid_profile = [
            {
                "candidate_name": "John Doe",
                "job_title": "Python Developer",
                # Missing company_name
                "strengths": [],
                "improvement_areas": [],
                "core_competencies": [],
                "preparation_requirements": [],
                "interview_strategy": []
            }
        ]
        self.assertFalse(client.validate_response(invalid_profile, "candidate", "profile"))
        
        # Test valid skills response
        valid_skills = [
            {
                "overall_score": 75,
                "overall_score_reasoning": {
                    "relevance": "Relevant skills",
                    "concerns": "Some concerns",
                    "impact": "Positive impact"
                },
                "all_sets": [
                    {
                        "set_name": "Technical Skills",
                        "set_score": 80,
                        "set_weight": 0.4,
                        "factors": [
                            {
                                "factor_name": "Python",
                                "required_score": 85,
                                "candidate_score": 75,
                                "score_reasoning": "Good knowledge",
                                "interview_questions": ["Q1", "Q2", "Q3"],
                                "tips": ["Tip1", "Tip2", "Tip3", "Tip4", "Tip5"],
                                "fact_check": {
                                    "job_evidence": "Required in job",
                                    "resume_evidence": "Listed in resume",
                                    "score_justification": "Score is justified",
                                    "hidden_insights": "Some insights",
                                    "strategic_value": "High value"
                                }
                            }
                        ]
                    }
                ]
            }
        ]
        self.assertTrue(client.validate_response(valid_skills, "candidate", "skills"))
        
        # Test invalid skills response (missing required field)
        invalid_skills = [
            {
                "overall_score": 75,
                # Missing overall_score_reasoning
                "all_sets": []
            }
        ]
        self.assertFalse(client.validate_response(invalid_skills, "candidate", "skills"))