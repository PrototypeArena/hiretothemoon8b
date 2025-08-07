# ==============================================================
# FILE: analysis/essential/config.py
# UPDATED WITH ANTHROPIC CLAUDE CONFIGURATION
# ==============================================================

import os
from django.conf import settings

ESSENTIAL_CONFIG = {
    # ========================================
    # ANTHROPIC CLAUDE MODEL CONFIGURATION
    # ========================================

    # The specific Claude model version to use
    'CLAUDE_MODEL': 'claude-3-5-sonnet-20241022',

    # Claude API generation settings
    'CLAUDE_GENERATION_CONFIG': {
        'temperature': 0.1,      # Lower temperature for more focused, consistent analysis
        'max_tokens': 8000,      # Maximum tokens for response
        'top_p': 0.95,          # Nucleus sampling parameter
    },

    # ========================================
    # BUSINESS LOGIC CONFIGURATION  
    # ========================================

    # How many credits this analysis costs the user
    # Essential analysis = 1 credit (cheaper than deep analysis which costs 5)
    'CREDIT_COST': 1,

    # ========================================
    # PROCESSING & RELIABILITY CONFIGURATION
    # ========================================

    # Maximum time (seconds) to wait for Claude API response before timing out
    'TIMEOUT_SECONDS': 120,

    # How many times to retry if the task fails (network issues, API errors, etc.)
    # Retry pattern: 1st retry after 60s, 2nd after 120s, 3rd after 180s
    'RETRY_ATTEMPTS': 3,

    # Celery queue name for essential analysis tasks 
    # Separates essential from deep analysis for different processing priorities
    'QUEUE_NAME': 'essential_queue',

    # ========================================
    # PROMPT TEMPLATE CONFIGURATION
    # ========================================

    # Path to candidate perspective prompt template
    # Contains the system prompt for analyzing from candidate's viewpoint
    'CANDIDATE_PROMPT_PATH': os.path.join(
        settings.BASE_DIR,
        'analysis/prompt_engineering/candidate_essential_analysis_prompts/candidate_profile_prompt.py'
    ),

    # Path to employer perspective prompt template  
    # Contains the system prompt for analyzing from employer's viewpoint
    'EMPLOYER_PROMPT_PATH': os.path.join(
        settings.BASE_DIR,
        'analysis/prompt_engineering/employer_essential_analysis_prompts/employer_profile_prompt.py'
    ),

    # ========================================
    # DATABASE CLASSIFICATION CONFIGURATION
    # ========================================

    # What type of analysis component this represents
    # 'profile' = comprehensive overview analysis (vs 'skills', 'experience', etc.)
    'COMPONENT_TYPE': 'profile',

    # Analysis complexity level  
    # 'essential' = basic analysis (vs 'deep' = comprehensive analysis)
    'ANALYSIS_LEVEL': 'essential',

    # ========================================
    # CLAUDE-SPECIFIC CONFIGURATION
    # ========================================

    # Maximum file size for resume uploads (in bytes)
    'MAX_RESUME_FILE_SIZE': 30 * 1024 * 1024,  # 30MB (Claude's PDF limit)

    # PDF processing configuration
    'PDF_CONFIG': {
        'max_pages': 100,        # Maximum number of pages Claude can process
        'extract_images': True,   # Whether to extract images from PDFs
        'extract_tables': True,   # Whether to extract table data
    },

    # Request timeout for file uploads (separate from generation timeout)
    'UPLOAD_TIMEOUT_SECONDS': 60,
}

# ========================================
# CONFIGURATION EXPLANATIONS:
# ========================================
# 
# Claude 3.5 Sonnet Configuration:
# - claude-3-5-sonnet-20241022: Latest version with PDF support
# - Temperature 0.1: More deterministic outputs for consistent analysis
# - Max tokens 8000: Sufficient for detailed analysis responses
# - Top-p 0.95: Good balance between creativity and focus
#
# PDF Processing:
# - Claude can handle PDFs up to 30MB and 100 pages
# - Supports text extraction, image analysis, and table parsing
# - Native PDF support without requiring external extraction
#
# Business Logic:
# - 1 credit cost maintains existing pricing model
# - 120 second timeout accommodates PDF processing time
# - 3 retry attempts for reliability