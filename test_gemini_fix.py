#!/usr/bin/env python
"""
Test script to verify Gemini API fix for 400 Bad Request errors.
This tests the corrected inline_data format for PDF uploads.

Run with: python test_gemini_fix.py
"""

import base64
import httpx
import asyncio
import json
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

# API Configuration
GEMINI_API_KEY = "AIzaSyBndrC9CbuZuMSa2EDuhxg0jAdZUnkzL_E"
GEMINI_MODEL = "gemini-2.5-flash"
API_ENDPOINT = f"https://generativelanguage.googleapis.com/v1/models/{GEMINI_MODEL}:generateContent"


async def test_gemini_pdf_api():
    """Test Gemini API with a small PDF and minimal prompt"""
    
    # Create a minimal test PDF (base64 encoded)
    # This is a tiny valid PDF that says "Test PDF"
    test_pdf_base64 = """JVBERi0xLjQKJeLjz9MKNCAwIG9iago8PC9MZW5ndGggODQvRmlsdGVyL0ZsYXRlRGVjb2RlPj4K
c3RyZWFtCnicK+QyUDBQCErNSU9NUSguLUpVyE9TyMxLzilNSVXIyU9OLVIwNALSDCBaLb6kpDQ5
Oy9VISm/RCE5Py8FpBYAmrkRfQplbmRzdHJlYW0KZW5kb2JqCjMgMCBvYmoKPDwvVHlwZS9QYWdl
L1BhcmVudCAyIDAgUi9SZXNvdXJjZXM8PC9Gb250PDwvRjEgNSAwIFI+Pi9FeHRHU3RhdGU8PC9H
UzcgNyAwIFI+Pi9Qcm9jU2V0Wy9QREYvVGV4dC9JbWFnZUIvSW1hZ2VDL0ltYWdlSV0+Pi9NZWRp
YUJveFswIDAgNjEyIDc5Ml0vQ29udGVudHMgNCAwIFIvR3JvdXA8PC9UeXBlL0dyb3VwL1MvVHJh
bnNwYXJlbmN5L0NTL0RldmljZVJHQj4+L1RhYnMvUy9TdHJ1Y3RQYXJlbnRzIDA+PgplbmRvYmoK
MiAwIG9iago8PC9UeXBlL1BhZ2VzL0NvdW50IDEvS2lkc1sgMyAwIFJdPj4KZW5kb2JqCjEgMCBv
YmoKPDwvVHlwZS9DYXRhbG9nL1BhZ2VzIDIgMCBSL0xhbmcoZW4tVVMpL1N0cnVjdFRyZWVSb290
IDggMCBSL01hcmtJbmZvPDwvTWFya2VkIHRydWU+Pj4+CmVuZG9iago5IDAgb2JqCjw8L0F1dGhv
cihUZXN0KS9DcmVhdG9yKFRlc3QpL1Byb2R1Y2VyKFRlc3QpL0NyZWF0aW9uRGF0ZShEOjIwMjQw
MTAxMDAwMDAwWikvTW9kRGF0ZShEOjIwMjQwMTAxMDAwMDAwWik+PgplbmRvYmoKNSAwIG9iago8
PC9UeXBlL0ZvbnQvU3VidHlwZS9UeXBlMS9CYXNlRm9udC9IZWx2ZXRpY2E+PgplbmRvYmoKNyAw
IG9iago8PC9UeXBlL0V4dEdTdGF0ZS9CTS9Ob3JtYWwvY2EgMT4+CmVuZG9iago4IDAgb2JqCjw8
L1R5cGUvU3RydWN0VHJlZVJvb3Q+PgplbmRvYmoKeHJlZgowIDEwCjAwMDAwMDAwMDAgNjU1MzUg
ZgowMDAwMDAwNDQxIDAwMDAwIG4KMDAwMDAwMDM4NCAwMDAwMCBuCjAwMDAwMDAxNjggMDAwMDAg
bgowMDAwMDAwMDE1IDAwMDAwIG4KMDAwMDAwMDY2MyAwMDAwMCBuCjAwMDAwMDA3MzAgMDAwMDAg
bgowMDAwMDAwNzQ0IDAwMDAwIG4KMDAwMDAwMDc5NyAwMDAwMCBuCjAwMDAwMDA1NDAgMDAwMDAg
bgp0cmFpbGVyCjw8L1NpemUgMTAvUm9vdCAxIDAgUi9JbmZvIDkgMCBSL0lEWzw4ODY0QTdGNkE5
MzQxMUVGQkJDMTAwNTA1NjJBMDgxND48ODg2NEE3RjZBOTM0MTFFRURCQ0EwMDUwNTYyQTA4MTQ+
XT4+CnN0YXJ0eHJlZgo4MzUKJSVFT0YK""".replace('\n', '')
    
    # Create a simple job description
    job_description = "Software Engineer position requiring Python and API development skills."
    
    # Create a minimal analysis prompt
    analysis_prompt = """Analyze this resume and provide a simple JSON response with:
    {
        "match_score": (number 0-100),
        "summary": "brief summary"
    }"""
    
    # Build request payload using corrected Gemini format
    request_payload = {
        "contents": [{
            "parts": [
                {
                    "inline_data": {
                        "mime_type": "application/pdf",
                        "data": test_pdf_base64.strip()
                    }
                },
                {
                    "text": f"Job Description: {job_description}\n\nAnalysis Instructions: {analysis_prompt}"
                }
            ]
        }],
        "generationConfig": {
            "temperature": 0.2,
            "topP": 0.8,
            "topK": 40,
            "maxOutputTokens": 2048
        }
    }
    
    logger.info(f"Testing Gemini API with model: {GEMINI_MODEL}")
    logger.info(f"Request payload size: {len(json.dumps(request_payload)):,} chars")
    
    try:
        # Make async HTTP request
        timeout = httpx.Timeout(connect=10.0, read=30.0, write=10.0, pool=10.0)
        
        async with httpx.AsyncClient(timeout=timeout) as client:
            response = await client.post(
                API_ENDPOINT,
                json=request_payload,
                headers={'x-goog-api-key': GEMINI_API_KEY}
            )
            
            logger.info(f"Response status: {response.status_code}")
            
            if response.status_code != 200:
                logger.error(f"Error response: {response.text}")
                return False
            
            # Parse successful response
            result = response.json()
            
            if 'candidates' in result and result['candidates']:
                response_text = result['candidates'][0]['content']['parts'][0]['text']
                logger.info(f"Success! Response: {response_text}")
                return True
            else:
                logger.error(f"Unexpected response structure: {json.dumps(result, indent=2)}")
                return False
                
    except Exception as e:
        logger.error(f"Exception occurred: {type(e).__name__}: {str(e)}")
        return False


def main():
    """Run the test"""
    logger.info("Starting Gemini API fix test...")
    
    # Run async test
    success = asyncio.run(test_gemini_pdf_api())
    
    if success:
        logger.info("TEST PASSED: Gemini API is working correctly with the new format!")
    else:
        logger.error("TEST FAILED: There are still issues with the Gemini API.")
    
    return 0 if success else 1


if __name__ == "__main__":
    exit(main())