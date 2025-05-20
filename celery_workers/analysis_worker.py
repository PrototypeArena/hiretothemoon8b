#!/usr/bin/env python
"""
Celery worker script for analysis tasks.
This script runs a Celery worker dedicated to processing analysis tasks.

Usage:
    python -m celery_workers.analysis_worker

To run with custom concurrency:
    CONCURRENCY=4 python -m celery_workers.analysis_worker
"""

import os
import sys
from django.conf import settings
from hire_to_the_moon.celery import app

if __name__ == '__main__':
    # Get the number of worker processes from environment or use default
    concurrency = os.environ.get('CONCURRENCY', '2')
    
    # Command line arguments
    argv = [
        'worker',
        '--hostname=analysis@%h',
        f'--concurrency={concurrency}',
        '--queues=analysis,essential_analysis,deep_analysis',
        '--loglevel=info',
        '--logfile=logs/celery_analysis_worker.log',
    ]
    
    # Start the worker
    app.worker_main(argv)