# Gemini SDK Integration Fix

## Problem Identified
The application was failing with `httpx.ReadTimeout` errors after 30 seconds when trying to analyze PDFs with Gemini. All 10 parallel requests were timing out.

## Root Cause
1. Using raw HTTP requests with `httpx` instead of the official `google-generativeai` SDK
2. Timeout set to only 30 seconds, which is insufficient for large PDF processing
3. Different approach than the working script which uses the SDK

## Changes Made

### 1. Updated `analysis/deep/orchestrator.py`
- Added import for `google.generativeai as genai`
- Configured SDK with API key
- Replaced `_async_call_gemini_ai_with_retry` method to use SDK instead of httpx
- SDK implementation:
  - Uploads PDF using `genai.upload_file()`
  - Uses `genai.GenerativeModel('gemini-2.5-flash')`
  - Handles temporary file creation for PDF upload
  - No explicit timeout needed - SDK handles this better

### 2. Updated `requirements.txt`
- Changed `google-genai>=0.8.0,<1.0.0` to `google-generativeai>=0.3.0`
- Added `httpx>=0.25.0` for other parts of the app

### 3. Key Differences in New Implementation
```python
# OLD: Raw HTTP with httpx
response = await client.post(
    'https://generativelanguage.googleapis.com/v1/models/gemini-2.5-flash:generateContent',
    json=request_payload,
    headers={'x-goog-api-key': self.api_key}
)

# NEW: Using SDK
pdf_file = await asyncio.to_thread(
    genai.upload_file,
    tmp_file_path,
    mime_type="application/pdf"
)
model = genai.GenerativeModel('gemini-2.5-flash')
response = await asyncio.to_thread(
    model.generate_content,
    [pdf_file, prompt_text]
)
```

## How to Test
1. Restart the Django server
2. Upload a resume and job description
3. Start the deep analysis
4. Check logs for "[SDK GEMINI]" messages instead of "[ASYNC GEMINI]"
5. Verify no more timeout errors

## Benefits
- Better timeout handling by the SDK
- Simpler code that matches the working script
- More reliable PDF processing
- Automatic retry and error handling by SDK