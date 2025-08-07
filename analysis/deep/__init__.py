# ====================================================================
# DEEP ANALYSIS MODULE - COMPLETE ISOLATION FROM ESSENTIAL ANALYSIS
# ====================================================================

"""
Employer Deep Analysis Module

This module provides comprehensive 10-dimensional analysis for employer perspective.
Completely isolated from essential analysis with its own processing logic.

Components:
- Profile: Comprehensive overview of candidate match
- Skills: Technical, soft, and transferable skills analysis  
- Experience: Work history relevance and achievements
- Culture: Cultural alignment and workplace preferences
- Performance: Potential job performance prediction
- Education: Educational qualification assessment
- Salary: Compensation expectation analysis
- Turnover: Retention risk evaluation
- Agility: Adaptability and learning assessment
- Alignment: Overall alignment between candidate and job requirements
"""

from .service import DeepAnalysisService
from .orchestrator import DeepAnalysisOrchestrator
from .prompt_manager import DeepAnalysisPromptManager

__all__ = [
    'DeepAnalysisService',
    'DeepAnalysisOrchestrator', 
    'DeepAnalysisPromptManager'
]