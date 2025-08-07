"""
Test prompt loading to verify full prompts are being used
"""

from django.core.management.base import BaseCommand
from analysis.deep.prompt_manager import DeepAnalysisPromptManager


class Command(BaseCommand):
    help = 'Test prompt loading and verify full prompts are loaded'

    def handle(self, *args, **options):
        self.stdout.write('\n=== TESTING PROMPT LOADING ===\n')
        
        prompt_manager = DeepAnalysisPromptManager()
        
        # Test all components
        components = ['profile', 'skills', 'experience', 'culture', 'performance', 
                     'education', 'salary', 'turnover', 'agility', 'alignment']
        
        self.stdout.write('PROMPT LENGTH ANALYSIS:')
        
        for component in components:
            try:
                prompt = prompt_manager.get_prompt(component)
                prompt_length = len(prompt)
                lines = prompt.count('\n')
                
                # Check if it's a fallback prompt (they're very short)
                is_fallback = 'Overall assessment score (0-100)' in prompt
                
                self.stdout.write(f"\n{component.upper()}:")
                self.stdout.write(f"  Length: {prompt_length:,} characters")
                self.stdout.write(f"  Lines: {lines}")
                self.stdout.write(f"  Is Fallback: {'YES - DANGER!' if is_fallback else 'NO'}")
                
                if is_fallback:
                    self.stdout.write(f"  CRITICAL ERROR: Using fallback prompt instead of full prompt!")
                
                # Show preview of prompt
                preview = prompt[:200] + "..." if len(prompt) > 200 else prompt
                self.stdout.write(f"  Preview: {preview}")
                
            except Exception as e:
                self.stdout.write(f"\n{component.upper()}: ERROR - {e}")
        
        # Validation check
        validation = prompt_manager.validate_prompts()
        self.stdout.write(f"\n\nVALIDATION RESULTS:")
        for component, is_valid in validation.items():
            status = "VALID" if is_valid else "INVALID"
            self.stdout.write(f"  {component}: {status}")
        
        self.stdout.write('\n=== TEST COMPLETE ===\n')