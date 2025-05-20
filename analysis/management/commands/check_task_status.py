import json
from django.core.management.base import BaseCommand, CommandError
from celery.result import AsyncResult
from hire_to_the_moon.celery import app


class Command(BaseCommand):
    help = 'Check the status of a Celery task'

    def add_arguments(self, parser):
        parser.add_argument('task_id', type=str, help='The task ID to check')

    def handle(self, *args, **options):
        task_id = options['task_id']
        
        try:
            # Get the task result
            task_result = AsyncResult(task_id, app=app)
            
            # Print task information
            self.stdout.write(f"Task ID: {task_id}")
            self.stdout.write(f"Status: {task_result.status}")
            
            # Additional information based on status
            if task_result.successful():
                self.stdout.write(f"Result: {json.dumps(task_result.result, indent=2)}")
            elif task_result.failed():
                self.stdout.write(f"Error: {task_result.result}")
                self.stdout.write(f"Traceback: {task_result.traceback}")
            
            # Return success
            self.stdout.write(self.style.SUCCESS(f'Task {task_id} status: {task_result.status}'))
            
        except Exception as e:
            raise CommandError(f'Error checking task status: {e}')