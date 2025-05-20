"""
Analysis tasks module.
Import all task functions here for easy access.
"""

from celery import shared_task
from .tasks.essential_analysis import process_essential_analysis
from .tasks.deep_analysis import (
    process_deep_analysis,
    process_component_analysis,
    finalize_analysis
)

# Export all tasks
__all__ = [
    'process_essential_analysis',
    'process_deep_analysis',
    'process_component_analysis',
    'finalize_analysis',
]