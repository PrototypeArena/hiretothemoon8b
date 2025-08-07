# HireToTheMoon Backend - AI-Powered Resume Analysis Pipeline

## Overview

HireToTheMoon is a Django-based AI-powered resume analysis system that employs **Multi-Agent LLM Framework** to provide comprehensive candidate evaluation. The system processes user-uploaded resumes (PDF) and job descriptions through **10 distinct analysis components**, each utilizing specialized prompts to generate structured JSON responses via Google's Gemini 2.5 Flash API.

## Current Architecture

### Core Processing Pipeline

```
User Input → Document Processing → Multi-Agent Analysis → Results Storage → API Response
     ↓              ↓                    ↓                    ↓              ↓
PDF Resume    PDF Extraction      10 Parallel LLM        PostgreSQL    Frontend
   +          +                   Analysis Tasks          JSON Data     Dashboard
Job Desc     Job Description           ↓                     ↓              ↓
                                 Gemini API calls      Structured       User Interface
                                 (streaming)           Responses
```

### Technology Stack

- **Backend Framework**: Django 5.2 with Django REST Framework
- **Database**: PostgreSQL with atomic transactions
- **LLM Integration**: Google Gemini 2.5 Flash API (streaming responses)
- **Parallel Processing**: Python ThreadPoolExecutor (up to 10 concurrent threads)
- **Task Management**: Celery for background processing
- **Authentication**: JWT-based authentication
- **File Processing**: PDF extraction and base64 encoding

## Multi-Agent Analysis Framework

### 10 Analysis Components

The system implements a **Multi-Agent Framework** where each component represents a specialized AI agent:

1. **Profile Analysis** - Master overview and candidate summary
2. **Skills Analysis** - Technical and soft skills evaluation
3. **Experience Analysis** - Work history and achievements assessment
4. **Culture Analysis** - Cultural fit and team compatibility
5. **Performance Analysis** - Job performance prediction
6. **Education Analysis** - Academic qualifications review
7. **Salary Analysis** - Compensation and market positioning
8. **Turnover Analysis** - Retention risk assessment
9. **Agility Analysis** - Adaptability and learning capacity
10. **Alignment Analysis** - Overall job-role fit evaluation

### Processing Flow

```mermaid
graph TD
    A[User Uploads Resume + Job Description] --> B[Document Validation]
    B --> C[PDF Processing & Base64 Encoding]
    C --> D[Create 10 Analysis Records]
    D --> E[ThreadPoolExecutor Initialization]
    E --> F[Parallel LLM Processing]
    
    F --> G1[Profile Agent]
    F --> G2[Skills Agent]
    F --> G3[Experience Agent]
    F --> G4[Culture Agent]
    F --> G5[Performance Agent]
    F --> G6[Education Agent]
    F --> G7[Salary Agent]
    F --> G8[Turnover Agent]
    F --> G9[Agility Agent]
    F --> G10[Alignment Agent]
    
    G1 --> H[Gemini API Call 1]
    G2 --> I[Gemini API Call 2]
    G3 --> J[Gemini API Call 3]
    G4 --> K[Gemini API Call 4]
    G5 --> L[Gemini API Call 5]
    G6 --> M[Gemini API Call 6]
    G7 --> N[Gemini API Call 7]
    G8 --> O[Gemini API Call 8]
    G9 --> P[Gemini API Call 9]
    G10 --> Q[Gemini API Call 10]
    
    H --> R[JSON Response 1]
    I --> S[JSON Response 2]
    J --> T[JSON Response 3]
    K --> U[JSON Response 4]
    L --> V[JSON Response 5]
    M --> W[JSON Response 6]
    N --> X[JSON Response 7]
    O --> Y[JSON Response 8]
    P --> Z[JSON Response 9]
    Q --> AA[JSON Response 10]
    
    R --> BB[Database Storage]
    S --> BB
    T --> BB
    U --> BB
    V --> BB
    W --> BB
    X --> BB
    Y --> BB
    Z --> BB
    AA --> BB
    
    BB --> CC[Frontend API Response]
```

## Current Performance Bottlenecks

### 🚨 **Critical Issue: 15-Minute Response Delays**

The system currently experiences **significant response delays** due to the following technical bottlenecks:

#### 1. **LLM API Reliability Issues**
- **Root Cause**: Gemini streaming API occasionally hangs mid-stream (1 out of 10 parallel calls)
- **Impact**: Random component failures causing 9/10 success rate instead of 10/10
- **Current Timeout**: 2000 seconds (33 minutes) to handle hanging calls
- **Manifestation**: Different components hang in different test runs (non-deterministic)

#### 2. **Sequential Processing Delays**
- **Parallel Processing**: 10 concurrent ThreadPoolExecutor tasks
- **Individual Component Time**: 1-9 minutes per successful component
- **Streaming Response Bottleneck**: `for chunk in stream` loop hangs indefinitely when API fails
- **No Chunk-Level Timeout**: Only as_completed() timeout protection

#### 3. **Database Transaction Overhead**
- **Atomic Transactions**: Each component uses select_for_update() for race condition prevention
- **Lock Contention**: 10 parallel database writes with row-level locking
- **JSON Processing**: Large response parsing and storage (65k+ character responses)

#### 4. **Memory and Resource Constraints**
- **PDF Processing**: Base64 encoding increases payload size by ~33%
- **Concurrent API Calls**: 10 simultaneous connections to Gemini API
- **Response Buffering**: Streaming responses accumulated in memory

### Current Timeout Configuration

```python
# settings.py
ANALYSIS_SETTINGS = {
    'ANALYSIS_TIMEOUT_SECONDS': 2000,  # 33 minutes
    'TASK_MAX_RETRIES': 3,
    'TASK_RETRY_DELAY': 5,
}
```

## Technical Implementation Details

### Core Files Structure

```
/analysis/
├── deep/
│   ├── parallel_processor.py      # ThreadPoolExecutor orchestration
│   ├── orchestrator.py            # Individual component processing
│   ├── prompt_manager.py          # 10 prompt templates management
│   └── service.py                 # API endpoints
├── prompt_engineering/
│   ├── employer_deep_analysis_prompts/
│   │   ├── employer_profile_prompt.py
│   │   ├── employer_skills_prompt.py
│   │   ├── employer_experience_prompt.py
│   │   ├── employer_culture_prompt.py
│   │   ├── employer_performance_prompt.py
│   │   ├── employer_education_prompt.py
│   │   ├── employer_salary_prompt.py
│   │   ├── employer_turnover_prompt.py
│   │   ├── employer_agility_prompt.py
│   │   └── employer_alignment_prompt.py
│   └── candidate_deep_analysis_prompts/
└── models.py                      # Database schema
```

### Key Implementation Classes

#### 1. **ParallelDeepAnalysisProcessor** (`parallel_processor.py:21`)
- **Purpose**: Orchestrates 10 parallel LLM analysis tasks
- **Core Method**: `process_deep_analysis_parallel()` (`parallel_processor.py:75`)
- **Threading**: `ThreadPoolExecutor(max_workers=10)` (`parallel_processor.py:120`)
- **Timeout Handling**: `as_completed(timeout=analysis_timeout)` (`parallel_processor.py:157`)

#### 2. **DeepAnalysisOrchestrator** (`orchestrator.py:21`)
- **Purpose**: Handles individual component processing
- **Core Method**: `_process_single_analysis()` (`orchestrator.py:95`)
- **API Integration**: `_call_gemini_ai()` (`orchestrator.py:227`)
- **Streaming Processing**: `for chunk in stream` (`orchestrator.py:287-293`)

#### 3. **DeepAnalysisPromptManager** (`prompt_manager.py:13`)
- **Purpose**: Manages 10 specialized prompt templates
- **Prompt Loading**: Dynamic module import (`prompt_manager.py:85`)
- **Component Mapping**: `PROMPT_FILE_MAPPING` (`prompt_manager.py:24`)

### Database Schema

```sql
-- Analysis requests
CREATE TABLE analysis_analysisrequest (
    id UUID PRIMARY KEY,
    user_id INTEGER,
    resume_pdf_data TEXT,           -- Base64 encoded PDF
    job_description TEXT,
    analysis_level VARCHAR(20),
    status VARCHAR(20),
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    overall_score FLOAT
);

-- Individual analysis results
CREATE TABLE analysis_analysisresult (
    id UUID PRIMARY KEY,
    request_id UUID,
    analysis_type_id INTEGER,
    result_data JSONB,              -- Structured LLM response
    score FLOAT,
    status VARCHAR(20),
    started_at TIMESTAMP,
    completed_at TIMESTAMP,
    error_message TEXT
);
```

### API Endpoints

```python
# Primary Analysis Endpoint
POST /api/analysis/deep/
{
    "resume_file": "base64_encoded_pdf",
    "job_description": "job_description_text",
    "analysis_level": "deep",
    "perspective": "employer"
}

# Response Structure
{
    "request_id": "uuid",
    "status": "processing|completed|failed",
    "components": [
        {
            "component_type": "profile",
            "status": "completed",
            "result_data": {...},
            "score": 85.5
        },
        // ... 9 more components
    ]
}
```

## Current Issues Summary

### 🔥 **Immediate Problems**

1. **Streaming API Reliability**: Gemini API randomly hangs (1/10 calls fail)
2. **No Chunk-Level Timeout**: Threads hang indefinitely on streaming responses
3. **Excessive Total Timeout**: 33-minute timeout masks real issues
4. **Non-Deterministic Failures**: Different components fail in different runs

### 💡 **Root Cause Analysis**

The **15-minute response delays** are primarily caused by:

1. **Gemini Streaming API Instability**: Random mid-stream hangs
2. **Inadequate Error Handling**: No timeout protection at chunk level
3. **Thread Blocking**: `for chunk in stream` loop blocks indefinitely
4. **Resource Contention**: 10 concurrent large payload API calls

### 🚀 **Recommended Solutions**

1. **Implement Chunk-Level Timeouts**: Add timeout protection for individual chunks
2. **API Call Retry Logic**: Enhanced retry mechanisms with exponential backoff
3. **Alternative LLM Integration**: Consider Claude 3.5 Sonnet or OpenAI GPT-4
4. **Response Streaming Optimization**: Implement non-blocking streaming with async/await
5. **Database Connection Pooling**: Optimize concurrent database operations

## Development Environment Setup

```bash
# Backend setup
cd "/mnt/c/Users/AI Hero/PycharmProjects/hiretothemoonbackend"
source .venv/bin/activate
pip install -r requirements.txt

# Database migrations
python manage.py migrate

# Create analysis types
python manage.py create_deep_analysis_types

# Run development server
python manage.py runserver
```

## Configuration

### Environment Variables

```bash
# Database
POSTGRES_HOST=localhost
POSTGRES_PORT=5432
POSTGRES_DB=hiretothemoon
POSTGRES_USER=postgres
POSTGRES_PASSWORD=your_password

# LLM APIs
GEMINI_API_KEY=your_gemini_api_key
ANTHROPIC_API_KEY=your_anthropic_api_key

# Django
SECRET_KEY=your_django_secret_key
DEBUG=True
```

### Key Settings

```python
# Analysis Configuration
ANALYSIS_SETTINGS = {
    'ANALYSIS_TIMEOUT_SECONDS': 2000,  # Current: 33 minutes
    'MAX_RESUME_SIZE_MB': 30,
    'MAX_RESUME_PAGES': 5,
    'MIN_JD_LENGTH': 1000,
    'MAX_JD_LENGTH': 100000,
}

# LLM Configuration
GEMINI_API_KEY = "AIzaSyBndrC9CbuZuMSa2EDuhxg0jAdZUnkzL_E"
```

## Monitoring and Debugging

### Log Files

```
/logs/
├── analysis.log        # Analysis processing logs
├── celery.log         # Background task logs
├── django.log         # General application logs
└── security.log       # Security-related logs
```

### Key Metrics

- **Success Rate**: Currently 90% (9/10 components complete)
- **Average Response Time**: 1-15 minutes per component
- **Database Performance**: 10 concurrent atomic transactions
- **Memory Usage**: High due to PDF base64 encoding and large JSON responses

---

**Last Updated**: January 2025  
**Version**: 1.0.0  
**Status**: 🔥 **Critical Performance Issues - Immediate Attention Required**