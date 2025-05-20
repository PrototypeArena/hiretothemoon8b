"""
Management command to test the Gemini API client implementation.

This command can be run using:
python manage.py test_gemini_api

It performs a basic analysis using a sample resume and job description
to test the Gemini API client implementation.
"""

import json
import os
import time
from django.core.management.base import BaseCommand
from django.conf import settings

from analysis.services.gemini_client import GeminiClient


class Command(BaseCommand):
    help = 'Test the Gemini API client implementation'
    
    def add_arguments(self, parser):
        parser.add_argument(
            '--perspective',
            type=str,
            default='candidate',
            help='Perspective to use (candidate or employer)'
        )
    
    def handle(self, *args, **options):
        perspective = options['perspective']
        if perspective not in ['candidate', 'employer']:
            self.stdout.write(self.style.ERROR(f"Invalid perspective: {perspective}. Use 'candidate' or 'employer'."))
            return
        
        # Load test data
        sample_resume = """
        John Doe
        Software Engineer

        EXPERIENCE
        Senior Software Engineer, ABC Tech (2020-Present)
        - Led development of a microservices architecture using Python and Django
        - Implemented CI/CD pipelines reducing deployment time by 50%
        - Mentored 5 junior engineers on best practices

        Software Engineer, XYZ Solutions (2018-2020)
        - Developed RESTful APIs serving over 1M requests per day
        - Redesigned database schema improving query performance by 30%
        - Implemented automated testing increasing code coverage to 85%

        EDUCATION
        MS Computer Science, University of Technology (2018)
        BS Computer Science, State University (2016)

        SKILLS
        Languages: Python, JavaScript, TypeScript, SQL
        Frameworks: Django, Flask, React, Express.js
        Tools: Git, Docker, Kubernetes, Jenkins
        """
        
        sample_job_description = """
        Senior Software Engineer - Backend

        ABOUT THE ROLE
        We're looking for a Senior Software Engineer to join our backend team. The ideal candidate will have strong experience in Python and Django, with a focus on building scalable and maintainable systems.

        RESPONSIBILITIES
        - Design and implement RESTful APIs and microservices
        - Improve system performance and reliability
        - Lead technical design discussions and code reviews
        - Mentor junior engineers and promote best practices
        - Collaborate with product and frontend teams

        REQUIREMENTS
        - 3+ years of experience in Python and Django
        - Strong understanding of RESTful API design principles
        - Experience with database design and optimization
        - Familiarity with testing and CI/CD practices
        - Bachelor's degree in Computer Science or related field

        PREFERRED QUALIFICATIONS
        - Experience with Docker and Kubernetes
        - Knowledge of cloud platforms (AWS, GCP)
        - Contributions to open source projects
        - Experience with high-traffic systems
        """
        
        # Load the appropriate prompt template
        try:
            # Get template path from settings
            templates_dir = settings.ANALYSIS_SETTINGS['PROMPT_TEMPLATES_DIR'][perspective]['essential']
            
            # Get the profile template
            file_path = os.path.join(templates_dir, 'candidate_profile_prompt.py' 
                                     if perspective == 'candidate' 
                                     else 'employer_profile_prompt.py')
            
            # Load the template
            template_content = {}
            with open(file_path, 'r') as file:
                exec(file.read(), template_content)
            
            prompt_template = template_content.get('profile_analysis')
            if not prompt_template:
                self.stdout.write(self.style.ERROR(f"Could not load profile analysis prompt template from {file_path}"))
                return
                
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error loading prompt template: {str(e)}"))
            return
        
        # Prepare input text by combining resume and job description
        input_text = f"""
        === RESUME ===
        {sample_resume}
        
        === JOB DESCRIPTION ===
        {sample_job_description}
        """
        
        # Initialize Gemini client
        gemini_client = GeminiClient()
        
        self.stdout.write(self.style.SUCCESS(f"Testing Gemini API client with {perspective} perspective..."))
        start_time = time.time()
        
        try:
            # Make the API call
            response = gemini_client.analyze_essential(
                text=input_text,
                perspective=perspective,
                prompt_template=prompt_template
            )
            
            end_time = time.time()
            total_time = end_time - start_time
            
            self.stdout.write(self.style.SUCCESS(f"API call successful! Took {total_time:.2f} seconds"))
            self.stdout.write(self.style.SUCCESS(f"Token count: {response.get('token_count', 'N/A')}"))
            self.stdout.write(self.style.SUCCESS(f"Processing time: {response.get('processing_time', 'N/A'):.2f} seconds"))
            
            # Format and print the result
            formatted_result = json.dumps(response["result"], indent=2)
            self.stdout.write(self.style.SUCCESS("\nResult:"))
            self.stdout.write(formatted_result)
            
        except Exception as e:
            self.stdout.write(self.style.ERROR(f"Error calling Gemini API: {str(e)}"))
            return