#!/bin/bash
# Script to run Celery beat scheduler

# Activate virtual environment if exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Set environment variables
export DJANGO_SETTINGS_MODULE=hire_to_the_moon.settings

# Run the beat scheduler
python -m celery_workers.beat