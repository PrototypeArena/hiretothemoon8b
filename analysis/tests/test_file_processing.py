import os
import tempfile
from io import BytesIO
from django.test import TestCase
from django.urls import reverse
from django.core.files.uploadedfile import SimpleUploadedFile
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from rest_framework import status
from ..models import Document
from ..file_processing.validators import (
    validate_resume_file_type,
    validate_resume_file_size,
    validate_job_description_length
)
from ..file_processing.services import (
    process_resume_file,
    process_job_description
)

User = get_user_model()


class FileProcessingValidatorsTestCase(TestCase):
    """
    Test case for file processing validators.
    """
    
    def setUp(self):
        """Set up test data."""
        self.user = User.objects.create_user(
            email='test@example.com',
            password='password123',
            first_name='Test',
            last_name='User',
            profile_type='Candidate'
        )
        
        # Create a simple PDF-like file
        self.pdf_content = b'%PDF-1.3\n1 0 obj\n<</Type/Catalog/Pages 2 0 R>>\nendobj\n2 0 obj\n<</Type/Pages/Kids[3 0 R]/Count 1>>\nendobj\n3 0 obj\n<</Type/Page/MediaBox[0 0 612 792]/Parent 2 0 R/Resources<<>>>>\nendobj\nxref\n0 4\n0000000000 65535 f \n0000000010 00000 n \n0000000053 00000 n \n0000000102 00000 n \ntrailer\n<</Size 4/Root 1 0 R>>\nstartxref\n178\n%%EOF'
        self.pdf_file = SimpleUploadedFile(
            'test.pdf',
            self.pdf_content,
            content_type='application/pdf'
        )
        
        # Create an invalid file (non-PDF)
        self.docx_content = b'PK\x03\x04' + b'\x00' * 100
        self.docx_file = SimpleUploadedFile(
            'test.docx',
            self.docx_content,
            content_type='application/vnd.openxmlformats-officedocument.wordprocessingml.document'
        )
        
        # Create another invalid file
        self.txt_file = SimpleUploadedFile(
            'test.txt',
            b'This is a plain text file',
            content_type='text/plain'
        )
    
    def test_validate_resume_file_type(self):
        """Test the resume file type validator with PDF-only requirement."""
        # Only PDF files should be valid now
        try:
            validate_resume_file_type(self.pdf_file)
        except Exception as e:
            self.fail(f"validate_resume_file_type raised {type(e).__name__} unexpectedly for PDF file!")
        
        # DOCX files should now be rejected
        from django.core.exceptions import ValidationError
        with self.assertRaises(ValidationError):
            validate_resume_file_type(self.docx_file)
        
        # Other invalid file types should also be rejected
        with self.assertRaises(ValidationError):
            validate_resume_file_type(self.txt_file)
    
    def test_validate_resume_file_size(self):
        """Test the resume file size validator."""
        # Create a large file
        large_file = SimpleUploadedFile(
            'large.pdf',
            b'%PDF-1.3' + b'\x00' * 10000000,  # 10MB
            content_type='application/pdf'
        )
        
        # Valid file size should not raise exceptions
        try:
            validate_resume_file_size(self.pdf_file)
        except Exception as e:
            self.fail(f"validate_resume_file_size raised {type(e).__name__} unexpectedly!")
        
        # File exceeding limit should raise ValidationError
        from django.core.exceptions import ValidationError
        with self.assertRaises(ValidationError):
            validate_resume_file_size(large_file)
    
    def test_validate_job_description_length(self):
        """Test the job description length validator."""
        # Valid length should not raise exceptions
        try:
            validate_job_description_length("This is a valid job description " * 50)  # Assuming min length is less than this
        except Exception as e:
            self.fail(f"validate_job_description_length raised {type(e).__name__} unexpectedly!")
        
        # Too short should raise ValidationError
        from django.core.exceptions import ValidationError
        with self.assertRaises(ValidationError):
            validate_job_description_length("Too short")


class FileProcessingServicesTestCase(TestCase):
    """
    Test case for file processing services.
    """
    
    def setUp(self):
        """Set up test data."""
        self.user = User.objects.create_user(
            email='test@example.com',
            password='password123',
            first_name='Test',
            last_name='User',
            profile_type='Candidate'
        )
        
        # Create a simple PDF-like file
        pdf_content = b'%PDF-1.3\n1 0 obj\n<</Type/Catalog/Pages 2 0 R>>\nendobj\n2 0 obj\n<</Type/Pages/Kids[3 0 R]/Count 1>>\nendobj\n3 0 obj\n<</Type/Page/MediaBox[0 0 612 792]/Parent 2 0 R/Resources<<>>>>\nendobj\nxref\n0 4\n0000000000 65535 f \n0000000010 00000 n \n0000000053 00000 n \n0000000102 00000 n \ntrailer\n<</Size 4/Root 1 0 R>>\nstartxref\n178\n%%EOF'
        self.pdf_file = SimpleUploadedFile(
            'test.pdf',
            pdf_content,
            content_type='application/pdf'
        )
        
        # Create job description text
        self.job_description = "This is a test job description " * 50  # Assuming min length is less than this
    
    def test_process_resume_file(self):
        """Test the resume file processing service with PDF-only support."""
        # Process the PDF file
        try:
            document, placeholder_text = process_resume_file(
                file=self.pdf_file,
                user=self.user,
                save_for_future=True,
                title="Test Resume"
            )
            
            # Check the returned document
            self.assertIsNotNone(document)
            self.assertEqual(document.user, self.user)
            self.assertEqual(document.title, "Test Resume")
            self.assertEqual(document.document_type, "resume")
            self.assertTrue(document.is_saved)
            self.assertEqual(document.content, "[PDF document - text not extracted]")
            self.assertEqual(document.word_count, 0)  # No words should be counted
            
            # Check metadata
            self.assertIn('page_count', document.metadata)
            self.assertIn('file_size', document.metadata)
            self.assertEqual(document.metadata['extraction_method'], 'none')
            
            # Check that it was saved to database
            self.assertEqual(Document.objects.count(), 1)
            self.assertEqual(Document.objects.first(), document)
            
            # Check that the placeholder text is returned
            self.assertEqual(placeholder_text, "[PDF document - text not extracted]")
            
        except Exception as e:
            self.fail(f"process_resume_file raised {type(e).__name__}: {str(e)}")
            
    def test_process_resume_file_rejects_non_pdf(self):
        """Test that the resume file processing service rejects non-PDF files."""
        # Try to process a DOCX file
        from ..file_processing.services import DocumentProcessingError
        
        with self.assertRaises(DocumentProcessingError):
            process_resume_file(
                file=self.docx_file,
                user=self.user,
                save_for_future=True,
                title="Test Resume"
            )
    
    def test_process_job_description(self):
        """Test the job description processing service."""
        # Process the job description
        try:
            document, normalized_text = process_job_description(
                text=self.job_description,
                user=self.user,
                save_for_future=True,
                title="Test Job Description"
            )
            
            # Check the returned document
            self.assertIsNotNone(document)
            self.assertEqual(document.user, self.user)
            self.assertEqual(document.title, "Test Job Description")
            self.assertEqual(document.document_type, "job_description")
            self.assertTrue(document.is_saved)
            self.assertEqual(document.content, self.job_description)
            
            # Check that it was saved to database
            self.assertEqual(Document.objects.count(), 1)
            self.assertEqual(Document.objects.first(), document)
            
        except Exception as e:
            self.fail(f"process_job_description raised {type(e).__name__}: {str(e)}")


class FileUploadAPITestCase(TestCase):
    """
    Test case for file upload API endpoints.
    """
    
    def setUp(self):
        """Set up test data."""
        self.client = APIClient()
        
        # Create test user with Candidate profile
        self.user = User.objects.create_user(
            email='test@example.com',
            password='password123',
            first_name='Test',
            last_name='User',
            profile_type='Candidate'
        )
        
        # Authenticate the client
        self.client.force_authenticate(user=self.user)
        
        # Create a simple PDF-like file
        pdf_content = b'%PDF-1.3\n1 0 obj\n<</Type/Catalog/Pages 2 0 R>>\nendobj\n2 0 obj\n<</Type/Pages/Kids[3 0 R]/Count 1>>\nendobj\n3 0 obj\n<</Type/Page/MediaBox[0 0 612 792]/Parent 2 0 R/Resources<<>>>>\nendobj\nxref\n0 4\n0000000000 65535 f \n0000000010 00000 n \n0000000053 00000 n \n0000000102 00000 n \ntrailer\n<</Size 4/Root 1 0 R>>\nstartxref\n178\n%%EOF'
        self.pdf_file = SimpleUploadedFile(
            'test.pdf',
            pdf_content,
            content_type='application/pdf'
        )
        
        # Create job description text
        self.job_description = "This is a test job description " * 50  # Assuming min length is less than this
    
    def test_upload_resume_endpoint(self):
        """Test the resume upload endpoint with PDF-only support."""
        url = reverse('analysis:upload-resume')
        
        # Valid request with PDF
        data = {
            'file': self.pdf_file,
            'title': 'Test Resume',
            'save_for_future': True
        }
        
        response = self.client.post(url, data, format='multipart')
        
        # Check the response
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('id', response.data)
        self.assertEqual(response.data['title'], 'Test Resume')
        self.assertEqual(response.data['document_type'], 'resume')
        self.assertEqual(response.data['content'], "[PDF document - text not extracted]")
        
        # Check that it was saved to database
        self.assertEqual(Document.objects.count(), 1)
        self.assertEqual(Document.objects.first().title, 'Test Resume')
        
    def test_upload_non_pdf_resume_rejected(self):
        """Test that non-PDF uploads are rejected."""
        url = reverse('analysis:upload-resume')
        
        # Invalid request with DOCX file
        data = {
            'file': self.docx_file,
            'title': 'Test Resume',
            'save_for_future': True
        }
        
        response = self.client.post(url, data, format='multipart')
        
        # Check that the response indicates failure
        self.assertEqual(response.status_code, status.HTTP_400_BAD_REQUEST)
        self.assertIn('error', response.data)
        
        # Check that nothing was saved to the database
        self.assertEqual(Document.objects.count(), 0)
    
    def test_submit_job_description_endpoint(self):
        """Test the job description submission endpoint."""
        url = reverse('analysis:submit-job-description')
        
        # Valid request
        data = {
            'text': self.job_description,
            'title': 'Test Job Description',
            'save_for_future': True
        }
        
        response = self.client.post(url, data, format='json')
        
        # Check the response
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertIn('id', response.data)
        self.assertEqual(response.data['title'], 'Test Job Description')
        self.assertEqual(response.data['document_type'], 'job_description')
        
        # Check that it was saved to database
        self.assertEqual(Document.objects.count(), 1)
        self.assertEqual(Document.objects.first().title, 'Test Job Description')


class SavedDocumentAPITestCase(TestCase):
    """
    Test case for saved document API endpoints.
    """
    
    def setUp(self):
        """Set up test data."""
        self.client = APIClient()
        
        # Create test user
        self.user = User.objects.create_user(
            email='test@example.com',
            password='password123',
            first_name='Test',
            last_name='User',
            profile_type='Candidate'
        )
        
        # Authenticate the client
        self.client.force_authenticate(user=self.user)
        
        # Create test documents
        self.resume = Document.objects.create(
            user=self.user,
            title='Saved Resume',
            document_type='resume',
            content='Resume content',
            is_saved=True
        )
        
        self.job_description = Document.objects.create(
            user=self.user,
            title='Saved Job Description',
            document_type='job_description',
            content='Job description content',
            is_saved=True
        )
    
    def test_list_saved_documents(self):
        """Test listing all saved documents."""
        url = reverse('analysis:documents-list')
        
        response = self.client.get(url)
        
        # Check the response
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 2)
        
        # Check document titles are in the response
        titles = [doc['title'] for doc in response.data]
        self.assertIn('Saved Resume', titles)
        self.assertIn('Saved Job Description', titles)
    
    def test_retrieve_saved_document(self):
        """Test retrieving a specific saved document."""
        url = reverse('analysis:documents-detail', args=[self.resume.id])
        
        response = self.client.get(url)
        
        # Check the response
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Saved Resume')
        self.assertEqual(response.data['document_type'], 'resume')
        self.assertEqual(response.data['content'], 'Resume content')
    
    def test_list_saved_resumes(self):
        """Test listing only saved resumes."""
        url = reverse('analysis:documents-saved-resumes')
        
        response = self.client.get(url)
        
        # Check the response
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['title'], 'Saved Resume')
        self.assertEqual(response.data[0]['document_type'], 'resume')
    
    def test_list_saved_job_descriptions(self):
        """Test listing only saved job descriptions."""
        url = reverse('analysis:documents-saved-job-descriptions')
        
        response = self.client.get(url)
        
        # Check the response
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(len(response.data), 1)
        self.assertEqual(response.data[0]['title'], 'Saved Job Description')
        self.assertEqual(response.data[0]['document_type'], 'job_description')
    
    def test_delete_saved_document(self):
        """Test deleting a saved document."""
        url = reverse('analysis:documents-detail', args=[self.resume.id])
        
        response = self.client.delete(url)
        
        # Check the response
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)
        
        # Check that it was deleted from database
        self.assertEqual(Document.objects.count(), 1)
        self.assertFalse(Document.objects.filter(id=self.resume.id).exists())