# Analysis App Documentation

This document describes the analysis functionality in the Hire to the Moon platform, which handles processing of resumes and job descriptions using Gemini LLM.

## Overview

The analysis app is responsible for:

1. Managing different types of analyses (Essential and Deep)
2. Processing resumes and job descriptions
3. Generating insights using Gemini LLM
4. Tracking analysis requests and results
5. Managing document storage

## Models

### AnalysisType

Defines the different types of analyses available in the system.

- **Perspective**: Candidate, Employer, or Both
- **Analysis Level**: Essential (1 credit) or Deep (5 credits)
- **Component Type**: Profile, Skills, Experience, Culture, Performance, Education, Salary, Turnover, Agility, or Alignment

### AnalysisRequest

Master record for an analysis request.

- Links to the user who requested the analysis
- Contains the resume and job description texts
- Tracks status, credits, and timing information
- Provides summary of analysis results

### AnalysisResult

Individual component result for an analysis.

- Links to the parent AnalysisRequest
- Tracks specific AnalysisType
- Contains detailed result data as JSON
- Maintains status, progress, and timing information
- Records performance metrics (token count, processing time)

### Document

Stores documents like resumes and job descriptions.

- Links to the user who owns the document
- Supports different document types (resume, job description)
- Maintains metadata (word count, page count, file size)
- Allows saving documents for future use

## Flow

1. User submits an analysis request with a resume and job description
2. System validates the inputs and reserves the required credits
3. For Essential analysis:
   - Single API call to Gemini using one prompt template
   - Creates one AnalysisResult record
4. For Deep analysis:
   - Nine parallel API calls to Gemini using specialized prompts
   - Creates nine AnalysisResult records, one for each component
5. Results are stored in the database and returned to the user
6. Credits are consumed or refunded based on the outcome

## Analysis Types

The system supports two main analysis levels:

### Essential Analysis (1 credit)

- Simple analysis of resume-job match
- Provides a quick overview of compatibility
- Single component: Profile

### Deep Analysis (5 credits)

- Comprehensive analysis of resume-job match
- Provides detailed insights across multiple components
- Nine components: Profile, Skills, Experience, Culture, Performance, Education, Salary, Turnover, Agility, Alignment

Each analysis level is available from both candidate and employer perspectives.

## Integration Points

The analysis app integrates with:

1. **Credits App**: For reserving and consuming credits
2. **User Accounts App**: For user information and access control
3. **Subscriptions App**: For determining user's subscription level
4. **Gemini LLM**: For processing analysis requests

## Configuration

Key settings for the analysis app:

```python
# Analysis settings
ANALYSIS_SETTINGS = {
    'ESSENTIAL_ANALYSIS_COST': 1,  # Credit cost for Essential analysis
    'DEEP_ANALYSIS_COST': 5,       # Credit cost for Deep analysis
    'MAX_RESUME_SIZE_MB': 30,      # Maximum resume file size in MB
    'MAX_RESUME_PAGES': 5,         # Maximum number of pages in a resume
    'MIN_JD_LENGTH': 1000,         # Minimum length for job descriptions (characters)
    'MAX_JD_LENGTH': 10000,        # Maximum length for job descriptions (characters)
    'PROMPT_TEMPLATES_DIR': {      # Paths to prompt templates
        'candidate': {
            'essential': 'path/to/candidate_essential_prompts',
            'deep': 'path/to/candidate_deep_prompts',
        },
        'employer': {
            'essential': 'path/to/employer_essential_prompts',
            'deep': 'path/to/employer_deep_prompts',
        }
    },
    'SUPPORTED_RESUME_FORMATS': ['application/pdf', 'application/msword', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'],
    'ANALYSIS_TIMEOUT_SECONDS': 300,  # Maximum time allowed for analysis processing
}
```

## Deep Analysis Implementation

The deep analysis functionality provides comprehensive insights into resume-job matches through multiple analysis components.

### Architecture

The deep analysis system is built around three main components:

1. **Prompt Template Loading**: Loads specialized prompts from pre-defined templates
2. **Component Analysis Processing**: Processes each analysis component in parallel
3. **Results Finalization**: Aggregates component results and finalizes the analysis

### Prompt Templates

Prompt templates are loaded from predefined directories:

- Candidate Deep Analysis: `/db_info/candidate_deep_analysis_prompts`
- Employer Deep Analysis: `/db_info/employer_deep_analysis_prompts`
- Candidate Essential Analysis: `/db_info/candidate_essential_analysis_prompts`
- Employer Essential Analysis: `/db_info/employer_essential_analysis_prompts`

The `PromptLoader` service handles loading and caching prompt templates for each component.

### Celery Task Flow

The deep analysis process uses Celery for asynchronous processing:

1. **process_deep_analysis**: Coordinator task that spawns child tasks
   - Validates the analysis request
   - Creates subtasks for each component
   - Schedules a finalization task

2. **process_component_analysis**: Processes a single analysis component
   - Loads the appropriate prompt template
   - Calls Gemini API with the specialized prompt
   - Validates and stores the result

3. **finalize_analysis**: Finalizes the analysis after all components complete
   - Checks if all components are complete
   - Calculates the overall score
   - Handles failed components and timeout scenarios
   - Manages credit consumption

### Gemini API Integration

The `GeminiClient` service handles interactions with the Gemini API:

- Constructs structured prompts with JSON response schemas
- Handles API errors and retries
- Validates responses against expected schemas
- Tracks token usage and processing times

### Response Validation

Each component has a specialized validation schema to ensure data quality:

- Format validation (required fields, data types)
- Component-specific validation logic
- Score calculation and normalization
- Error handling and logging

### Error Handling

The system includes robust error handling:

- Task-level retry mechanisms
- Timeout detection and handling
- Component-specific error tracking
- Credit reservation protection
- Comprehensive logging

### Testing

Deep analysis functionality includes comprehensive testing:

- Unit tests for prompt loading
- Integration tests for component analysis
- End-to-end tests for the full analysis flow
- Mock testing for Gemini API interactions

## Implementation Status

The following tasks have been completed:

1. ✅ **File Upload & Processing** (Task #10)
2. ✅ **Core Analysis API** (Task #11)
3. ✅ **Celery Integration** (Task #12)
4. ✅ **Essential Analysis Implementation** (Task #13)
5. ✅ **Deep Analysis Implementation** (Task #14)
6. ✅ **Gemini API Client** (Task #15)
7. ✅ **Prompt Template Management** (Task #16)
8. ✅ **Data Privacy Filtering** (Task #17)
9. ✅ **Response Validation and Parsing** (Task #18)

## Future Tasks

Future enhancements to the analysis system could include:

1. **Advanced Analytics**: Add aggregated insights across multiple analyses
2. **Feedback Loop**: Incorporate user feedback to improve analysis accuracy
3. **Custom Prompts**: Allow users to customize analysis prompts
4. **Performance Optimization**: Further optimize processing times and token usage
5. **Additional Analysis Types**: Expand the analysis offerings with new components