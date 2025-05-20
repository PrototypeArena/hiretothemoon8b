#!/usr/bin/env python
"""
Celery beat script for running scheduled tasks.
This script runs a Celery beat scheduler for periodic tasks.

Usage:
    python -m celery_workers.beat
"""

import os
import sys
from django.conf import settings
from hire_to_the_moon.celery import app

if __name__ == '__main__':
    # Command line arguments
    argv = [
        'beat',
        '--loglevel=info',
        '--logfile=logs/celery_beat.log',
        '--pidfile=logs/celery_beat.pid',
        '--schedule=logs/celerybeat-schedule',
    ]
    
    # Start the beat scheduler
    app.start(argv)