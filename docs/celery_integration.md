# Celery Integration

This document outlines the Celery integration for asynchronous task processing in the Hire To The Moon backend.

## Overview

Celery is integrated to handle asynchronous processing of analyses, particularly for Deep Analysis which requires multiple parallel API calls to the Gemini LLM. The implementation follows a queue-based architecture with dedicated workers for different task types.

## Configuration

### Broker and Backend

The system uses Redis as both the message broker and result backend:

- **Broker**: Redis database 0 (`redis://localhost:6379/0`)
- **Result Backend**: Redis database 1 (`redis://localhost:6379/1`)

### Queue Structure

The following queues are configured:

- **default**: General purpose queue for miscellaneous tasks
- **analysis**: Primary queue for analysis tasks
- **essential_analysis**: Dedicated queue for essential analysis tasks (1 credit)
- **deep_analysis**: Dedicated queue for deep analysis tasks (5 credits)
- **email**: Queue for email sending tasks
- **maintenance**: Queue for system maintenance tasks (credit expiration, etc.)

### Worker Types

Two types of workers are configured:

1. **Analysis Workers**: Process analysis tasks from the analysis, essential_analysis, and deep_analysis queues
2. **Maintenance Workers**: Process maintenance tasks from the maintenance and email queues

### Task Routing

Tasks are automatically routed to the appropriate queue based on their module path:

- `analysis.tasks.*` → analysis queue
- `analysis.tasks.essential_analysis.*` → essential_analysis queue
- `analysis.tasks.deep_analysis.*` → deep_analysis queue
- `user_accounts.tasks.send_*` → email queue
- `credits.tasks.*` → maintenance queue
- `subscriptions.tasks.*` → maintenance queue

## Running Celery

### Starting Workers

To start a general Celery worker:

```bash
./run_celery_worker.sh
```

To start an analysis worker:

```bash
./run_celery_analysis_worker.sh
```

You can control concurrency with the CONCURRENCY environment variable:

```bash
CONCURRENCY=4 ./run_celery_analysis_worker.sh
```

### Starting Beat Scheduler

To start the Celery beat scheduler for periodic tasks:

```bash
./run_celery_beat.sh
```

## Monitoring

### Logs

Celery logs are stored in the following locations:

- Main worker log: `logs/celery.log`
- Analysis worker log: `logs/celery_analysis_worker.log`
- Beat scheduler log: `logs/celery_beat.log`

### Task Status Checking

To check the status of a specific task:

```bash
python manage.py check_task_status <task_id>
```

## Task Architecture

### Base Tasks

- **BaseAnalysisTask**: Base class for all analysis tasks with common error handling and logging
- **AnalysisTask**: Extended class with analysis-specific functionality like status updates and credit management

### Essential Analysis

Essential Analysis (1 credit) is processed by a single task:

- `process_essential_analysis`: Processes a single API call to get a profile analysis

### Deep Analysis

Deep Analysis (5 credits) uses multiple coordinated tasks:

1. `process_deep_analysis`: Coordinator task that spawns component tasks
2. `process_component_analysis`: Processes a single component (skills, experience, etc.)
3. `finalize_analysis`: Checks if all components are complete and finalizes the analysis

## Error Handling and Retries

- Tasks are configured to retry up to 3 times with exponential backoff
- Credit reservations are automatically refunded if the analysis fails
- Detailed error logging is implemented for debugging
- Timeouts are enforced to prevent hung tasks

## Architecture Diagram

```
                       ┌─────────────────┐
                       │  Django API     │
                       │    Endpoint     │
                       └────────┬────────┘
                                │ Creates Analysis Request
                                ▼
┌──────────────────────────────────────────────────┐
│                   Celery Tasks                   │
│                                                  │
│  ┌───────────────┐          ┌───────────────┐   │
│  │   Essential   │          │     Deep      │   │
│  │   Analysis    │          │   Analysis    │   │
│  │ (Single Call) │          │ (Coordinator) │   │
│  └───────┬───────┘          └───────┬───────┘   │
│          │                          │           │
│          │                          │ Spawns    │
│          │                          ▼           │
│          │            ┌───────────────────────┐ │
│          │            │  Component Analysis   │ │
│          │            │    (Multiple Tasks)   │ │
│          │            └───────────┬───────────┘ │
│          │                        │             │
│          │                        │             │
│          │                        ▼             │
│          │               ┌────────────────┐     │
│          └──────────────►│  Finalization  │     │
│                          │      Task      │     │
│                          └────────────────┘     │
└──────────────────────────────────────────────────┘
                          │
                          │ Updates
                          ▼
                ┌─────────────────────┐
                │   Analysis Result   │
                │    in Database      │
                └─────────────────────┘
```