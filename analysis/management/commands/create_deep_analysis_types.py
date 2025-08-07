# ====================================================================
# MANAGEMENT COMMAND: CREATE DEEP ANALYSIS TYPES
# ====================================================================

from django.core.management.base import BaseCommand
from django.db import transaction
from analysis.models import AnalysisType


class Command(BaseCommand):
    help = 'Create the 10 deep analysis types in the database'

    def handle(self, *args, **options):
        """
        Create all 10 deep analysis types for employer perspective.
        """
        self.stdout.write('Creating deep analysis types...')
        
        # Define the 10 deep analysis types
        deep_analysis_types = [
            {
                'name': 'Employer Profile Deep Analysis',
                'slug': 'employer-profile-deep',
                'description': 'Comprehensive profile overview and candidate assessment for employers',
                'component_type': 'profile',
                'analysis_level': 'deep',
                'perspective': 'employer',
                'credit_cost': 1,  # Part of 10-credit deep analysis package
                'prompt_template': 'analysis/prompt_engineering/employer_deep_analysis_prompts/employer_profile_prompt.py'
            },
            {
                'name': 'Employer Skills Deep Analysis',
                'slug': 'employer-skills-deep',
                'description': 'In-depth technical and soft skills analysis for employer evaluation',
                'component_type': 'skills',
                'analysis_level': 'deep',
                'perspective': 'employer',
                'credit_cost': 1,
                'prompt_template': 'analysis/prompt_engineering/employer_deep_analysis_prompts/employer_skills_prompt.py'
            },
            {
                'name': 'Employer Experience Deep Analysis',
                'slug': 'employer-experience-deep',
                'description': 'Comprehensive work experience and achievement evaluation',
                'component_type': 'experience',
                'analysis_level': 'deep',
                'perspective': 'employer',
                'credit_cost': 1,
                'prompt_template': 'analysis/prompt_engineering/employer_deep_analysis_prompts/employer_experience_prompt.py'
            },
            {
                'name': 'Employer Culture Deep Analysis',
                'slug': 'employer-culture-deep',
                'description': 'Cultural fit and workplace preference assessment',
                'component_type': 'culture',
                'analysis_level': 'deep',
                'perspective': 'employer',
                'credit_cost': 1,
                'prompt_template': 'analysis/prompt_engineering/employer_deep_analysis_prompts/employer_culture_prompt.py'
            },
            {
                'name': 'Employer Performance Deep Analysis',
                'slug': 'employer-performance-deep',
                'description': 'Job performance prediction and potential assessment',
                'component_type': 'performance',
                'analysis_level': 'deep',
                'perspective': 'employer',
                'credit_cost': 1,
                'prompt_template': 'analysis/prompt_engineering/employer_deep_analysis_prompts/employer_performance_prompt.py'
            },
            {
                'name': 'Employer Education Deep Analysis',
                'slug': 'employer-education-deep',
                'description': 'Educational qualification and learning background evaluation',
                'component_type': 'education',
                'analysis_level': 'deep',
                'perspective': 'employer',
                'credit_cost': 1,
                'prompt_template': 'analysis/prompt_engineering/employer_deep_analysis_prompts/employer_education_prompt.py'
            },
            {
                'name': 'Employer Salary Deep Analysis',
                'slug': 'employer-salary-deep',
                'description': 'Compensation expectation and salary alignment analysis',
                'component_type': 'salary',
                'analysis_level': 'deep',
                'perspective': 'employer',
                'credit_cost': 1,
                'prompt_template': 'analysis/prompt_engineering/employer_deep_analysis_prompts/employer_salary_prompt.py'
            },
            {
                'name': 'Employer Turnover Deep Analysis',
                'slug': 'employer-turnover-deep',
                'description': 'Employee retention risk and turnover probability assessment',
                'component_type': 'turnover',
                'analysis_level': 'deep',
                'perspective': 'employer',
                'credit_cost': 1,
                'prompt_template': 'analysis/prompt_engineering/employer_deep_analysis_prompts/employer_turnover_prompt.py'
            },
            {
                'name': 'Employer Agility Deep Analysis',
                'slug': 'employer-agility-deep',
                'description': 'Adaptability, learning agility, and change management assessment',
                'component_type': 'agility',
                'analysis_level': 'deep',
                'perspective': 'employer',
                'credit_cost': 1,
                'prompt_template': 'analysis/prompt_engineering/employer_deep_analysis_prompts/employer_agility_prompt.py'
            },
            {
                'name': 'Employer Alignment Deep Analysis',
                'slug': 'employer-alignment-deep',
                'description': 'Overall alignment between candidate and job requirements',
                'component_type': 'alignment',
                'analysis_level': 'deep',
                'perspective': 'employer',
                'credit_cost': 1,
                'prompt_template': 'analysis/prompt_engineering/employer_deep_analysis_prompts/employer_alignment_prompt.py'
            }
        ]
        
        created_count = 0
        updated_count = 0
        
        with transaction.atomic():
            for analysis_type_data in deep_analysis_types:
                analysis_type, created = AnalysisType.objects.get_or_create(
                    slug=analysis_type_data['slug'],
                    defaults=analysis_type_data
                )
                
                if created:
                    created_count += 1
                    self.stdout.write(
                        self.style.SUCCESS(f'Created: {analysis_type.name}')
                    )
                else:
                    # Update existing type with new data
                    for key, value in analysis_type_data.items():
                        if key != 'slug':  # Don't update slug
                            setattr(analysis_type, key, value)
                    analysis_type.save()
                    updated_count += 1
                    self.stdout.write(
                        self.style.WARNING(f'Updated: {analysis_type.name}')
                    )
        
        self.stdout.write(
            self.style.SUCCESS(
                f'\nDeep analysis types setup complete:\n'
                f'- Created: {created_count} new types\n'
                f'- Updated: {updated_count} existing types\n'
                f'- Total: {created_count + updated_count} deep analysis types'
            )
        )
        
        # Verify all types are created
        deep_types_count = AnalysisType.objects.filter(
            analysis_level='deep',
            perspective='employer'
        ).count()
        
        if deep_types_count == 10:
            self.stdout.write(
                self.style.SUCCESS(
                    f'VERIFICATION PASSED: {deep_types_count} deep analysis types found in database'
                )
            )
        else:
            self.stdout.write(
                self.style.ERROR(
                    f'VERIFICATION FAILED: Expected 10 types, found {deep_types_count}'
                )
            )