#!/bin/bash
# Script to run Celery analysis worker

# Activate virtual environment if exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Set environment variables
export DJANGO_SETTINGS_MODULE=hire_to_the_moon.settings
export CONCURRENCY=${CONCURRENCY:-2}

# Run the analysis worker
python -m celery_workers.analysis_worker