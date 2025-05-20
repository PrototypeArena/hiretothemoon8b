#!/bin/bash
# Script to run Celery worker with appropriate settings

# Activate virtual environment if exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Set environment variables
export DJANGO_SETTINGS_MODULE=hire_to_the_moon.settings

# Run the Celery worker
python -m celery -A hire_to_the_moon worker -l info --concurrency=2