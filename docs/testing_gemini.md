# Testing Gemini API Integration

This document provides instructions for testing the Gemini API integration for Essential Analysis.

## Automated Tests

Run the unit tests for the Gemini client:

```bash
# Run all tests
python manage.py test analysis.tests.test_gemini_client

# Run a specific test
python manage.py test analysis.tests.test_gemini_client.TestGeminiClient.test_analyze_essential_candidate
```

## Manual Testing

A management command is provided for manual testing:

```bash
# Test with candidate perspective (default)
python manage.py test_gemini_api

# Test with employer perspective
python manage.py test_gemini_api --perspective employer
```

## Testing the Full Flow

To test the full analysis flow:

1. Ensure your database is set up and migrations are applied:
   ```bash
   python manage.py migrate
   ```

2. Load the required fixtures:
   ```bash
   python manage.py loaddata analysis/fixtures/analysis_types.json
   ```

3. Create a test user with credits:
   ```bash
   python manage.py shell
   ```

   ```python
   from django.contrib.auth import get_user_model
   from credits.models import CreditBalance

   # Create a test user
   User = get_user_model()
   user = User.objects.create_user(
       email='test@example.com',
       password='testpassword',
       first_name='Test',
       last_name='User',
       profile_type='Candidate'
   )

   # Add credits
   CreditBalance.objects.create(
       user=user,
       balance=10,
       subscription_credits=10
   )
   ```

4. Start the Celery worker:
   ```bash
   celery -A hire_to_the_moon worker -l info -Q essential_analysis
   ```

5. Create a test resume and job description in a Django shell:
   ```python
   from analysis.services import AnalysisService
   from analysis.file_processing.services import process_job_description
   
   # Sample resume text
   resume_text = """
   John Doe
   Software Engineer

   EXPERIENCE
   Senior Software Engineer, ABC Tech (2020-Present)
   - Led development of a microservices architecture using Python and Django
   - Implemented CI/CD pipelines reducing deployment time by 50%
   - Mentored 5 junior engineers on best practices

   EDUCATION
   MS Computer Science, University of Technology (2018)
   """
   
   # Sample job description
   job_description = """
   Senior Software Engineer - Backend

   ABOUT THE ROLE
   We're looking for a Senior Software Engineer to join our backend team.

   REQUIREMENTS
   - 3+ years of experience in Python and Django
   - Strong understanding of RESTful API design principles
   - Experience with database design and optimization
   """
   
   # Process job description
   jd_doc, jd_text = process_job_description(text=job_description, user=user, save_for_future=True)
   
   # Create analysis request
   analysis = AnalysisService.create_analysis_request(
       user=user,
       analysis_level='essential',
       resume_text=resume_text,
       job_description_id=jd_doc.id,
       save_documents=True
   )
   
   print(f"Created analysis with ID: {analysis.id}")
   ```

6. Check the analysis status:
   ```python
   from analysis.models import AnalysisRequest
   
   # Replace with the actual ID from the previous step
   analysis_id = '123e4567-e89b-12d3-a456-426614174000'
   
   analysis = AnalysisRequest.objects.get(id=analysis_id)
   print(f"Status: {analysis.status}")
   print(f"Results: {analysis.results.first().result_data}")
   ```

## Troubleshooting

If you encounter any issues:

1. **API Key Issues**: Verify the API key `AIzaSyBtQGo4L4cto-MVPah2D8P7FpL6nnSgxDU` is active and has access to Gemini 2.5 Flash.

2. **Missing Dependencies**: Ensure all dependencies are installed:
   ```bash
   pip install -r requirements.txt
   ```

3. **Celery Connection Issues**: Make sure Redis is running and accessible:
   ```bash
   redis-cli ping
   ```

4. **Error Logs**: Check the logs for detailed error messages:
   ```bash
   tail -f logs/analysis.log
   ```

5. **Prompt Template Issues**: Verify the prompt templates exist in the correct locations and have the expected format.