@echo off
echo Starting Optimized Celery Worker for Immediate Task Processing...
cd "C:\Users\AI Hero\PycharmProjects\hiretothemoonbackend"
.venv\Scripts\python.exe -m celery -A hire_to_the_moon worker ^
  --loglevel=info ^
  --pool=solo ^
  --queues=essential_queue,essential_analysis,default ^
  --without-gossip ^
  --without-mingle ^
  --without-heartbeat ^
  --concurrency=1
pause