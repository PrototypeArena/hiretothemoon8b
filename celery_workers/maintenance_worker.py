#!/usr/bin/env python
"""
Celery worker script for maintenance tasks.
This script runs a Celery worker dedicated to processing maintenance tasks.

Usage:
    python -m celery_workers.maintenance_worker

To run with custom concurrency:
    CONCURRENCY=2 python -m celery_workers.maintenance_worker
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
        '--hostname=maintenance@%h',
        f'--concurrency={concurrency}',
        '--queues=maintenance,email',
        '--loglevel=info',
        '--logfile=logs/celery_maintenance_worker.log',
    ]
    
    # Start the worker
    app.worker_main(argv)