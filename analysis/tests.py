from django.test import TestCase
from django.contrib.auth import get_user_model
from .models import AnalysisType, AnalysisRequest, AnalysisResult, Document

User = get_user_model()


class AnalysisModelsTestCase(TestCase):
    """
    Test case for the analysis app models.
    """
    
    def setUp(self):
        """Set up test data."""
        # Create test user
        self.user = User.objects.create_user(
            email='test@example.com',
            password='password123',
            first_name='Test',
            last_name='User',
            profile_type='Candidate'
        )
        
        # Create test analysis type
        self.analysis_type = AnalysisType.objects.create(
            name='Test Analysis',
            slug='test-analysis',
            description='Test analysis description',
            component_type='profile',
            analysis_level='essential',
            perspective='candidate',
            is_active=True,
            credit_cost=1,
            prompt_template='test_prompt.py'
        )
        
        # Create test document
        self.document = Document.objects.create(
            user=self.user,
            title='Test Resume',
            document_type='resume',
            content='Test resume content',
            is_saved=True
        )
        
        # Create test analysis request
        self.analysis_request = AnalysisRequest.objects.create(
            user=self.user,
            analysis_level='essential',
            perspective='candidate',
            resume_text='Test resume content',
            job_description='Test job description',
            credit_cost=1
        )
        
        # Create test analysis result
        self.analysis_result = AnalysisResult.objects.create(
            request=self.analysis_request,
            analysis_type=self.analysis_type,
            status='pending',
            progress=0.0,
            result_data={}
        )
    
    def test_analysis_type_model(self):
        """Test the AnalysisType model."""
        self.assertEqual(str(self.analysis_type), 'Test Analysis (Essential Analysis, Candidate)')
        self.assertEqual(self.analysis_type.credit_cost, 1)
        self.assertTrue(self.analysis_type.is_active)
    
    def test_document_model(self):
        """Test the Document model."""
        self.assertEqual(str(self.document), 'Test Resume (Resume)')
        self.assertEqual(self.document.user, self.user)
        self.assertEqual(self.document.document_type, 'resume')
        self.assertTrue(self.document.is_saved)
    
    def test_analysis_request_model(self):
        """Test the AnalysisRequest model."""
        self.assertEqual(self.analysis_request.user, self.user)
        self.assertEqual(self.analysis_request.analysis_level, 'essential')
        self.assertEqual(self.analysis_request.status, 'pending')
        self.assertEqual(self.analysis_request.credit_cost, 1)
        self.assertFalse(self.analysis_request.is_complete)
    
    def test_analysis_result_model(self):
        """Test the AnalysisResult model."""
        self.assertEqual(self.analysis_result.request, self.analysis_request)
        self.assertEqual(self.analysis_result.analysis_type, self.analysis_type)
        self.assertEqual(self.analysis_result.status, 'pending')
        self.assertEqual(self.analysis_result.progress, 0.0)
        self.assertFalse(self.analysis_result.is_complete)
    
    def test_analysis_request_component_count(self):
        """Test the component_count property."""
        self.assertEqual(self.analysis_request.component_count, 1)
        
        # Add another result
        AnalysisResult.objects.create(
            request=self.analysis_request,
            analysis_type=self.analysis_type,
            status='completed',
            progress=1.0,
            result_data={}
        )
        
        # Refresh the request from the database
        self.analysis_request.refresh_from_db()
        
        # Test the component count
        self.assertEqual(self.analysis_request.component_count, 2)
        self.assertEqual(self.analysis_request.completed_component_count, 1)