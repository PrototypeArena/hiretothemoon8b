import os
from celery import Celery
from django.conf import settings

# Set the default Django settings module
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hire_to_the_moon.settings')

# Create the Celery app
app = Celery('hire_to_the_moon')

# Using a string here means the worker doesn't have to serialize
# the configuration object to child processes.
app.config_from_object('django.conf:settings', namespace='CELERY')

# Load task modules from all registered Django app configs.
app.autodiscover_tasks()

# Default queue for all tasks
app.conf.task_default_queue = 'default'

# Configure task queues
app.conf.task_queues = {
    'default': {
        'exchange': 'default',
        'routing_key': 'default',
    },
    'analysis': {
        'exchange': 'analysis',
        'routing_key': 'analysis',
    },
    'essential_analysis': {
        'exchange': 'essential_analysis',
        'routing_key': 'essential_analysis',
    },
    'deep_analysis': {
        'exchange': 'deep_analysis',
        'routing_key': 'deep_analysis',
    },
    'email': {
        'exchange': 'email',
        'routing_key': 'email',
    },
    'maintenance': {
        'exchange': 'maintenance',
        'routing_key': 'maintenance',
    },
}

# Configure task routes (mapping tasks to queues)
app.conf.task_routes = {
    # Analysis tasks
    'analysis.tasks.*': {'queue': 'analysis'},
    'analysis.tasks.essential_analysis.*': {'queue': 'essential_analysis'},
    'analysis.tasks.deep_analysis.*': {'queue': 'deep_analysis'},
    
    # Email tasks
    'user_accounts.tasks.send_*': {'queue': 'email'},
    
    # Maintenance tasks
    'credits.tasks.*': {'queue': 'maintenance'},
    'subscriptions.tasks.*': {'queue': 'maintenance'},
}

# Task serialization format
app.conf.task_serializer = 'json'
app.conf.result_serializer = 'json'
app.conf.accept_content = ['json']

# Task result backend settings
app.conf.result_backend = 'redis://localhost:6379/1'
app.conf.result_expires = 60 * 60 * 24  # Results expire after 24 hours

# Task execution settings
app.conf.task_acks_late = True  # Tasks are acknowledged after the task is executed
app.conf.worker_prefetch_multiplier = 1  # Only prefetch one task at a time
app.conf.task_time_limit = 60 * 30  # Hard time limit (30 minutes)
app.conf.task_soft_time_limit = 60 * 25  # Soft time limit (25 minutes)

# Retry settings
app.conf.task_default_retry_delay = 5  # 5 seconds delay between retries
app.conf.task_max_retries = 3  # Maximum of 3 retries

# Beat schedule for periodic tasks
app.conf.beat_schedule = {
    'process-expired-reservations': {
        'task': 'credits.tasks.process_expired_reservations',
        'schedule': 60.0 * 10,  # Run every 10 minutes
        'options': {'queue': 'maintenance'},
    },
    'reset-monthly-credits': {
        'task': 'credits.tasks.reset_monthly_credits',
        'schedule': 60.0 * 60 * 24,  # Run daily
        'options': {'queue': 'maintenance'},
    },
}


@app.task(bind=True)
def debug_task(self):
    """
    Debug task that can be used to test Celery connectivity.
    """
    print(f'Request: {self.request!r}')