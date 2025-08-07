# ====================================================================
# DEEP ANALYSIS PROMPT MANAGER - LOADS 10 ANALYSIS PROMPTS
# ====================================================================

import logging
import os
from typing import Dict, Optional
from django.conf import settings

logger = logging.getLogger('analysis.deep')


class DeepAnalysisPromptManager:
    """
    Manages loading and accessing the 10 deep analysis prompts.
    
    Handles:
    - Loading prompts from employer_deep_analysis_prompts directory
    - Caching prompts for performance
    - Mapping component types to prompt files
    """
    
    # Component type to prompt file mapping
    PROMPT_FILE_MAPPING = {
        'profile': 'employer_profile_prompt.py',
        'skills': 'employer_skills_prompt.py',
        'experience': 'employer_experience_prompt.py',
        'culture': 'employer_culture_prompt.py',
        'performance': 'employer_performance_prompt.py',
        'education': 'employer_education_prompt.py',
        'salary': 'employer_salary_prompt.py',
        'turnover': 'employer_turnover_prompt.py',
        'agility': 'employer_agility_prompt.py',
        'alignment': 'employer_alignment_prompt.py'
    }
    
    def __init__(self):
        self.prompts_cache: Dict[str, str] = {}
        self.prompts_dir = os.path.join(
            settings.BASE_DIR,
            'analysis',
            'prompt_engineering',
            'employer_deep_analysis_prompts'
        )
        
        # Load all prompts at initialization
        self._load_all_prompts()
    
    def get_prompt(self, component_type: str) -> str:
        """
        Get the prompt for a specific component type.
        
        Args:
            component_type: One of the 10 analysis component types
            
        Returns:
            str: The prompt template for the component
            
        Raises:
            ValueError: If component_type is not supported
        """
        if component_type not in self.PROMPT_FILE_MAPPING:
            raise ValueError(f"Unsupported component type: {component_type}")
        
        if component_type not in self.prompts_cache:
            self._load_prompt(component_type)
        
        return self.prompts_cache[component_type]
    
    def _load_all_prompts(self):
        """
        Load all 10 prompts into cache at initialization.
        """
        logger.info("Loading all deep analysis prompts")
        
        for component_type in self.PROMPT_FILE_MAPPING:
            try:
                self._load_prompt(component_type)
                logger.debug(f"Loaded {component_type} prompt")
            except Exception as e:
                logger.error(f"Failed to load {component_type} prompt: {str(e)}")
        
        logger.info(f"Loaded {len(self.prompts_cache)} deep analysis prompts")
    
    def _load_prompt(self, component_type: str):
        """
        Load a specific prompt from its file.
        """
        prompt_filename = self.PROMPT_FILE_MAPPING[component_type]
        prompt_file_path = os.path.join(self.prompts_dir, prompt_filename)
        
        if not os.path.exists(prompt_file_path):
            raise FileNotFoundError(f"Prompt file not found: {prompt_file_path}")
        
        try:
            # Import the prompt module dynamically
            module_name = prompt_filename.replace('.py', '')
            
            # Add the prompts directory to Python path temporarily
            import sys
            if self.prompts_dir not in sys.path:
                sys.path.insert(0, self.prompts_dir)
            
            try:
                # Import the module
                prompt_module = __import__(module_name)
                
                # Get the prompt variable (should be the main prompt string)
                prompt_content = self._extract_prompt_from_module(prompt_module, component_type)
                
                # Cache the prompt
                self.prompts_cache[component_type] = prompt_content
                
            finally:
                # Remove from path to avoid conflicts
                if self.prompts_dir in sys.path:
                    sys.path.remove(self.prompts_dir)
                
        except Exception as e:
            logger.error(f"CRITICAL ERROR loading prompt for {component_type}: {str(e)}", exc_info=True)
            # REMOVED DANGEROUS FALLBACK - We want the system to fail loudly instead of silently using tiny prompts
            raise Exception(f"Failed to load critical prompt for {component_type}: {str(e)}. Analysis cannot proceed without proper prompts.")
    
    def _extract_prompt_from_module(self, prompt_module, component_type: str) -> str:
        """
        Extract the prompt content from the loaded module.
        
        The prompt files contain variables with the actual prompt content.
        This method identifies and extracts the main prompt variable.
        """
        # Common variable names for prompts in the files
        possible_prompt_vars = [
            f'{component_type}_analysis',
            f'employer_{component_type}_prompt', 
            f'{component_type}_prompt',
            'analysis_prompt',
            'prompt',
            'main_prompt'
        ]
        
        # Look for the prompt variable
        for var_name in possible_prompt_vars:
            if hasattr(prompt_module, var_name):
                prompt_content = getattr(prompt_module, var_name)
                if isinstance(prompt_content, str) and len(prompt_content) > 100:
                    logger.debug(f"Found prompt in variable '{var_name}' for {component_type}")
                    return prompt_content
        
        # If no specific variable found, look for any string variable with substantial content
        for attr_name in dir(prompt_module):
            if not attr_name.startswith('_'):
                attr_value = getattr(prompt_module, attr_name)
                if isinstance(attr_value, str) and len(attr_value) > 100:
                    logger.debug(f"Using variable '{attr_name}' as prompt for {component_type}")
                    return attr_value
        
        raise ValueError(f"No suitable prompt content found in {component_type} prompt module")
    
    
    def reload_prompts(self):
        """
        Reload all prompts from files (useful for development).
        """
        logger.info("Reloading all deep analysis prompts")
        self.prompts_cache.clear()
        self._load_all_prompts()
    
    def get_available_components(self) -> list:
        """
        Get list of available component types.
        """
        return list(self.PROMPT_FILE_MAPPING.keys())
    
    def validate_prompts(self) -> Dict[str, bool]:
        """
        Validate that all prompts are loaded and contain content.
        
        Returns:
            Dict mapping component_type -> is_valid
        """
        validation_results = {}
        
        for component_type in self.PROMPT_FILE_MAPPING:
            try:
                prompt = self.get_prompt(component_type)
                validation_results[component_type] = len(prompt.strip()) > 100
            except Exception as e:
                logger.error(f"Validation failed for {component_type}: {str(e)}")
                validation_results[component_type] = False
        
        return validation_results