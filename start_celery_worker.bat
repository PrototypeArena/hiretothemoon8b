@echo off
echo Starting Celery Worker for Essential Analysis...
cd "C:\Users\AI Hero\PycharmProjects\hiretothemoonbackend"
.venv\Scripts\python.exe -m celery -A hire_to_the_moon worker --loglevel=info --concurrency=2 --queues=essential_analysis
pause