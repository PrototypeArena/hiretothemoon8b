# Gemini API Integration

This document outlines the implementation of Gemini API integration for Essential Analysis in the Hire To The Moon backend.

## Overview

The Essential Analysis feature uses Google's Gemini 2.5 Flash model to analyze resumes and job descriptions. The analysis provides insights from either candidate or employer perspectives, helping users understand job matches, identify strengths and weaknesses, and prepare for interviews.

## Architecture

The integration follows a layered architecture:

1. **GeminiClient**: A dedicated client class that handles API communication, error handling, and response processing.
2. **Task Implementation**: Celery task that uses the client to execute analyses asynchronously.
3. **Service Layer**: Connecting the Celery tasks to the Django application's services.
4. **Configuration**: API keys and settings management.

## Components

### GeminiClient

Located at `/analysis/services/gemini_client.py`, this class handles:

- API key management
- Request formatting with structured JSON output
- Error handling with retries
- Response validation
- Performance metrics (token counts, processing time)

Key features:
- Uses tenacity for retry logic
- Provides structured JSON response for consistent data structure
- Handles different perspective types (candidate/employer)
- Includes error handling for API timeouts and connection issues

### Essential Analysis Task

Located at `/analysis/tasks/essential_analysis.py`, this Celery task:

- Loads the appropriate prompt template based on perspective
- Prepares the input text by combining resume and job description
- Makes the API call using the GeminiClient
- Processes and validates the response
- Calculates a match score based on the model's output
- Updates the database with results and status
- Handles credit management (reservation, consumption, refunds)

### Testing

Two testing components are provided:

1. **Unit Tests**: `/analysis/tests/test_gemini_client.py` verifies the client's functionality through mocked responses.
2. **Manual Test Command**: `/analysis/management/commands/test_gemini_api.py` allows for real-world testing of the API integration.

## Configuration

The system uses the following key configurations:

- **API Key**: Set to `AIzaSyBtQGo4L4cto-MVPah2D8P7FpL6nnSgxDU` for Gemini API access
- **Model**: Uses Gemini 2.5 Flash for fast processing and structured outputs
- **Templates**: Uses prompt templates from the configured settings directories
- **Response Schemas**: Defines JSON schemas for structured output based on perspective

## Usage

The analysis flow works as follows:

1. User submits a resume and job description for analysis
2. System reserves credits and creates an analysis request
3. Celery task is triggered to perform the analysis
4. Task loads the appropriate prompt template
5. GeminiClient makes the API call with structured output
6. Results are saved to the database and credits are consumed
7. User can access the analysis results through the API

## Dependencies

Added dependencies:
- `google-generativeai>=0.3.2,<0.4.0` - Official Google Generative AI SDK
- `tenacity>=8.2.3,<8.3.0` - For retry logic

## Next Steps

Future improvements could include:
1. Add support for both perspectives in a single analysis for premium users
2. Implement token usage monitoring and limits
3. Add caching for frequent analysis patterns
4. Enhance error handling with more specific error types
5. Implement result validation against predefined schemas