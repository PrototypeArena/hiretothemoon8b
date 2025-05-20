"""
Prompt template loader for analysis services.

This module provides functionality for loading prompt templates from specified
directories and mapping them to analysis types and perspectives.
"""

import os
import sys
import importlib.util
import logging
from typing import Dict, Any, Optional, List, Union
from pathlib import Path
from django.conf import settings

logger = logging.getLogger(__name__)

# Define paths to prompt template directories
CANDIDATE_DEEP_ANALYSIS_PROMPTS_DIR = os.path.join(
    settings.BASE_DIR, "..", "db_info", "candidate_deep_analysis_prompts"
)
CANDIDATE_ESSENTIAL_ANALYSIS_PROMPTS_DIR = os.path.join(
    settings.BASE_DIR, "..", "db_info", "candidate_essential_analysis_prompts"
)
EMPLOYER_DEEP_ANALYSIS_PROMPTS_DIR = os.path.join(
    settings.BASE_DIR, "..", "db_info", "employer_deep_analysis_prompts"
)
EMPLOYER_ESSENTIAL_ANALYSIS_PROMPTS_DIR = os.path.join(
    settings.BASE_DIR, "..", "db_info", "employer_essential_analysis_prompts"
)


class PromptLoader:
    """
    Loads and manages prompt templates for analysis services.
    
    This class handles loading prompt templates from the specified directories
    and mapping them to the appropriate analysis types and perspectives.
    """
    
    # Cache for loaded prompts
    _prompt_cache = {}
    
    @classmethod
    def load_prompt(cls, component_type: str, perspective: str, analysis_level: str) -> str:
        """
        Load a prompt template for the specified component type, perspective, and analysis level.
        
        Args:
            component_type: The type of component to analyze (e.g., 'profile', 'skills', etc.)
            perspective: Either 'candidate' or 'employer'
            analysis_level: Either 'essential' or 'deep'
            
        Returns:
            The prompt template text
            
        Raises:
            ValueError: If the prompt template cannot be found
        """
        cache_key = f"{perspective}_{analysis_level}_{component_type}"
        
        if cache_key in cls._prompt_cache:
            return cls._prompt_cache[cache_key]
        
        # Determine the directory to load from
        if perspective == 'candidate' and analysis_level == 'deep':
            prompt_dir = CANDIDATE_DEEP_ANALYSIS_PROMPTS_DIR
            file_prefix = 'candidate_'
        elif perspective == 'candidate' and analysis_level == 'essential':
            prompt_dir = CANDIDATE_ESSENTIAL_ANALYSIS_PROMPTS_DIR
            file_prefix = 'candidate_'
        elif perspective == 'employer' and analysis_level == 'deep':
            prompt_dir = EMPLOYER_DEEP_ANALYSIS_PROMPTS_DIR
            file_prefix = 'employer_'
        elif perspective == 'employer' and analysis_level == 'essential':
            prompt_dir = EMPLOYER_ESSENTIAL_ANALYSIS_PROMPTS_DIR
            file_prefix = 'employer_'
        else:
            raise ValueError(f"Invalid perspective or analysis level: {perspective}, {analysis_level}")
        
        # Construct the expected filename
        filename = f"{file_prefix}{component_type}_prompt.py"
        file_path = os.path.join(prompt_dir, filename)
        
        # Check if the file exists
        if not os.path.exists(file_path):
            raise ValueError(f"Prompt template file not found: {file_path}")
        
        try:
            # Load the module using importlib
            spec = importlib.util.spec_from_file_location(f"{file_prefix}{component_type}_prompt", file_path)
            module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(module)
            
            # Extract the prompt template
            variable_name = f"{component_type}_analysis"
            if not hasattr(module, variable_name):
                raise ValueError(f"Prompt template variable '{variable_name}' not found in {file_path}")
            
            prompt_template = getattr(module, variable_name)
            
            # Cache the result
            cls._prompt_cache[cache_key] = prompt_template
            
            return prompt_template
            
        except Exception as e:
            logger.error(f"Error loading prompt template from {file_path}: {str(e)}", exc_info=True)
            raise ValueError(f"Error loading prompt template: {str(e)}")
    
    @classmethod
    def get_all_prompts(cls) -> Dict[str, Dict[str, Dict[str, str]]]:
        """
        Load all available prompt templates.
        
        Returns:
            A nested dictionary mapping perspective -> analysis_level -> component_type -> prompt
        """
        result = {
            'candidate': {
                'deep': {},
                'essential': {}
            },
            'employer': {
                'deep': {},
                'essential': {}
            }
        }
        
        component_types = [
            'profile', 'skills', 'experience', 'culture', 'performance',
            'education', 'salary', 'turnover', 'agility', 'alignment'
        ]
        
        for perspective in ['candidate', 'employer']:
            for analysis_level in ['deep', 'essential']:
                for component_type in component_types:
                    try:
                        prompt = cls.load_prompt(component_type, perspective, analysis_level)
                        result[perspective][analysis_level][component_type] = prompt
                    except ValueError:
                        # Skip if prompt not found
                        pass
        
        return result