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

# Import essential analysis tasks after Django is ready
def import_essential_tasks():
    try:
        from analysis.essential.task import process_essential_analysis
        print(f"✅ Imported essential analysis task: {process_essential_analysis.name}")
        return True
    except Exception as e:
        print(f"❌ Failed to import essential analysis task: {e}")
        return False

# Register the import function to be called when worker starts
app.autodiscover_tasks(['analysis.essential'])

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
    # Essential Analysis tasks
    'analysis.essential.task.process_essential_analysis': {'queue': 'essential_analysis'},
    
    # Analysis tasks
    'analysis.tasks.*': {'queue': 'analysis'},
    'analysis.tasks.essential_analysis.*': {'queue': 'essential_analysis'},
    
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

# Task result backend settings are loaded from settings.py
# Using django-db for both broker and result backend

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