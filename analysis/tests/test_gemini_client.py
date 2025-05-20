"""
Tests for the Gemini API client.

These tests validate that the Gemini client works as expected for Essential Analysis.
"""

import unittest
import json
from unittest.mock import patch, MagicMock

from django.test import TestCase
from django.conf import settings

from analysis.services.gemini_client import GeminiClient


class MockGeminiResponse:
    """Mock for Gemini API response"""
    
    def __init__(self, result_data):
        # Create a function call structure with args
        function_call = MagicMock()
        function_call.args = result_data
        
        # Create a part with the function call
        part = MagicMock()
        part.function_call = function_call
        
        # Create content with the part
        content = MagicMock()
        content.parts = [part]
        
        # Create candidate with content
        candidate = MagicMock()
        candidate.content = content
        
        # Set candidates property
        self.candidates = [candidate]
        
        # Mock usage metadata
        self.usage_metadata = MagicMock()
        self.usage_metadata.total_token_count = 1500


class TestGeminiClient(TestCase):
    """Test cases for the Gemini API client."""
    
    def setUp(self):
        self.client = GeminiClient()
        self.test_text = """
        === RESUME ===
        John Doe
        Software Engineer with 5 years of experience
        Skills: Python, Django, JavaScript
        
        === JOB DESCRIPTION ===
        Looking for a Software Engineer with Python experience
        """
        self.test_prompt = "Analyze the resume and job description"
    
    @patch('google.generativeai.GenerativeModel')
    def test_analyze_essential_candidate(self, mock_generative_model):
        """Test essential analysis with candidate perspective"""
        # Set up the mock response
        mock_model = MagicMock()
        mock_model.generate_content.return_value = MockGeminiResponse([{
            "candidate_name": "John Doe",
            "job_title": "Software Engineer",
            "company_name": "Tech Company",
            "strengths": [
                {
                    "strength": "Python experience",
                    "question": "How have you used Python?",
                    "response_strategy": "Talk about your projects",
                    "evidence": "5 years of experience"
                }
            ],
            "improvement_areas": [
                {
                    "area": "Limited JavaScript",
                    "question": "How comfortable are you with JavaScript?",
                    "positioning_strategy": "Mention your eagerness to learn",
                    "evidence": "Not mentioned extensively in resume"
                }
            ],
            "core_competencies": [
                {
                    "competency": "Python development",
                    "question": "Tell me about your Python experience",
                    "response_strategy": "Discuss frameworks used",
                    "evidence": "5 years of experience"
                }
            ],
            "preparation_requirements": [
                {
                    "focus_area": "JavaScript knowledge",
                    "preparation_strategy": "Review JavaScript basics"
                }
            ],
            "interview_strategy": [
                "Focus on Python experience"
            ]
        }])
        mock_generative_model.return_value = mock_model
        
        # Call the method
        result = self.client.analyze_essential(
            text=self.test_text,
            perspective='candidate',
            prompt_template=self.test_prompt
        )
        
        # Assertions
        self.assertIn("result", result)
        self.assertIn("token_count", result)
        self.assertIn("processing_time", result)
        
        self.assertEqual(result["token_count"], 1500)
        self.assertIsInstance(result["result"], list)
        self.assertEqual(len(result["result"]), 1)
        self.assertEqual(result["result"][0]["candidate_name"], "John Doe")
        self.assertEqual(len(result["result"][0]["strengths"]), 1)
        self.assertEqual(len(result["result"][0]["improvement_areas"]), 1)
        
    @patch('google.generativeai.GenerativeModel')
    def test_analyze_essential_employer(self, mock_generative_model):
        """Test essential analysis with employer perspective"""
        # Set up the mock response
        mock_model = MagicMock()
        mock_model.generate_content.return_value = MockGeminiResponse([{
            "candidate_name": "John Doe",
            "job_title": "Software Engineer",
            "company_name": "Tech Company",
            "red_flags": [
                {
                    "flag": "Limited JavaScript experience",
                    "question": "Tell me about your JavaScript projects",
                    "tip": "Look for hesitation",
                    "fact_check": "Resume doesn't mention JavaScript projects"
                }
            ],
            "green_flags": [
                {
                    "flag": "Strong Python experience",
                    "question": "Describe your Python projects",
                    "tip": "Look for specific details",
                    "fact_check": "5 years of experience mentioned"
                }
            ],
            "critical_gaps": [
                {
                    "gap": "No cloud experience",
                    "question": "Have you worked with AWS?",
                    "tip": "Assess willingness to learn",
                    "fact_check": "No mention of cloud in resume"
                }
            ],
            "competencies": [
                {
                    "competency": "Python development",
                    "question": "Explain your Python workflow",
                    "tip": "Look for testing practices",
                    "fact_check": "5 years mentioned in resume"
                }
            ],
            "validations": [
                {
                    "validation": "Verify Python experience",
                    "explanation": "Ask for code samples"
                }
            ],
            "interview_rubric": [
                "Assess technical skills first"
            ]
        }])
        mock_generative_model.return_value = mock_model
        
        # Call the method
        result = self.client.analyze_essential(
            text=self.test_text,
            perspective='employer',
            prompt_template=self.test_prompt
        )
        
        # Assertions
        self.assertIn("result", result)
        self.assertIn("token_count", result)
        self.assertIn("processing_time", result)
        
        self.assertEqual(result["token_count"], 1500)
        self.assertIsInstance(result["result"], list)
        self.assertEqual(len(result["result"]), 1)
        self.assertEqual(result["result"][0]["candidate_name"], "John Doe")
        self.assertEqual(len(result["result"][0]["red_flags"]), 1)
        self.assertEqual(len(result["result"][0]["green_flags"]), 1)
        
    @patch('google.generativeai.GenerativeModel')
    def test_error_handling(self, mock_generative_model):
        """Test error handling in the client"""
        # Set up the mock to raise an exception
        mock_model = MagicMock()
        mock_model.generate_content.side_effect = ValueError("API error")
        mock_generative_model.return_value = mock_model
        
        # Call the method and expect an exception
        with self.assertRaises(ValueError):
            self.client.analyze_essential(
                text=self.test_text,
                perspective='candidate',
                prompt_template=self.test_prompt
            )


if __name__ == '__main__':
    unittest.main()