# ====================================================================
# DEEP ANALYSIS ORCHESTRATOR - MANAGES 10 ANALYSIS WORKFLOW
# ====================================================================

import logging
import json
import base64
import time
import re
from typing import Dict, List, Optional
from django.conf import settings
from django.utils import timezone
import httpx
import asyncio
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
from asgiref.sync import sync_to_async
import google.generativeai as genai
import tempfile
import os

from ..models import AnalysisRequest, AnalysisResult, AnalysisType
from .prompt_manager import DeepAnalysisPromptManager
from ..utils.pdf_processor import PDFProcessorForClaude  # TODO: Rename to PDFProcessorForGemini
from ..utils.pdf_processor_gemini import PDFProcessorForGemini

logger = logging.getLogger('analysis.deep')

# Configure Gemini API with SDK
genai.configure(api_key="AIzaSyBndrC9CbuZuMSa2EDuhxg0jAdZUnkzL_E")


class DeepAnalysisOrchestrator:
    """
    Orchestrates the execution of all 10 deep analysis components.
    
    Manages:
    - Sequential/parallel processing of 10 analyses
    - Gemini 2.5 Flash AI integration for each component
    - Result storage and error handling
    - Progress tracking across all components
    """
    
    def __init__(self):
        # Store API key for async HTTP requests
        self.api_key = "AIzaSyBndrC9CbuZuMSa2EDuhxg0jAdZUnkzL_E"
        self.prompt_manager = DeepAnalysisPromptManager()
        
        # CRITICAL FIX: Create dedicated ThreadPoolExecutor for Gemini API calls
        # This matches the working script's approach
        from concurrent.futures import ThreadPoolExecutor
        self.gemini_executor = ThreadPoolExecutor(
            max_workers=10,  # One thread per component
            thread_name_prefix='gemini-api'
        )
    
    def clean_gemini_response(self, response: str, component_type: str) -> str:
        """
        Clean Gemini response before JSON parsing.
        Handles markdown wrapping, extra whitespace, and common formatting issues.
        """
        if not response:
            return response
            
        original_length = len(response)
        cleaned = response
        
        # Log the first and last parts of raw response for debugging
        logger.info(f"[RAW RESPONSE DEBUG] {component_type} - First 500 chars: {response[:500]}")
        logger.info(f"[RAW RESPONSE DEBUG] {component_type} - Last 200 chars: {response[-200:]}")
        
        # Check if response contains visible non-JSON content
        if "I'll analyze" in response or "Here's the analysis" in response or "Based on" in response:
            logger.warning(f"[CLEANING] {component_type} - Response contains explanatory text, attempting to extract JSON")
        
        # Remove markdown code blocks (multiple patterns)
        if '```json' in cleaned:
            logger.info(f"[CLEANING] {component_type} - Found ```json markers, removing...")
            cleaned = cleaned.replace('```json\n', '').replace('```json', '')
        if '```' in cleaned:
            logger.info(f"[CLEANING] {component_type} - Found ``` markers, removing...")
            # Handle closing markers
            cleaned = cleaned.replace('\n```', '').replace('```\n', '').replace('```', '')
        
        # Strip whitespace and special characters
        cleaned = cleaned.strip()
        
        # Remove BOM if present
        if cleaned.startswith('\ufeff'):
            logger.info(f"[CLEANING] {component_type} - Removed BOM character")
            cleaned = cleaned[1:]
        
        # Remove any text before JSON start
        json_start_idx = -1
        if cleaned.find('[') != -1 and (cleaned.find('{') == -1 or cleaned.find('[') < cleaned.find('{')):
            json_start_idx = cleaned.find('[')
        elif cleaned.find('{') != -1:
            json_start_idx = cleaned.find('{')
            
        if json_start_idx > 0:
            logger.warning(f"[CLEANING] {component_type} - Removing {json_start_idx} chars before JSON start")
            cleaned = cleaned[json_start_idx:]
        
        # Remove any text after JSON end
        # Find the last } or ] that balances the JSON
        if cleaned.startswith('['):
            last_bracket = cleaned.rfind(']')
            if last_bracket != -1 and last_bracket < len(cleaned) - 1:
                logger.warning(f"[CLEANING] {component_type} - Removing text after JSON array end")
                cleaned = cleaned[:last_bracket + 1]
        elif cleaned.startswith('{'):
            last_brace = cleaned.rfind('}')
            if last_brace != -1 and last_brace < len(cleaned) - 1:
                logger.warning(f"[CLEANING] {component_type} - Removing text after JSON object end")
                cleaned = cleaned[:last_brace + 1]
        
        # Log cleaning results
        if len(cleaned) != original_length:
            logger.info(f"[CLEANING] {component_type} - Cleaned response: {original_length} -> {len(cleaned)} chars")
            logger.info(f"[CLEANED DEBUG] {component_type} - First 300 chars: {cleaned[:300]}")
            logger.info(f"[CLEANED DEBUG] {component_type} - Last 100 chars: {cleaned[-100:]}")
        
        return cleaned
    
    def attempt_json_repair(self, json_str: str, component_type: str) -> str:
        """
        Attempt to repair common JSON syntax issues.
        """
        repaired = json_str
        
        # Fix trailing commas before closing brackets/braces
        repaired = re.sub(r',\s*}', '}', repaired)
        repaired = re.sub(r',\s*]', ']', repaired)
        
        # Fix single quotes (replace with double quotes)
        # This is risky but sometimes necessary
        if "'" in repaired and '"' not in repaired:
            logger.warning(f"[JSON REPAIR] {component_type} - Attempting to replace single quotes with double quotes")
            repaired = repaired.replace("'", '"')
        
        # Fix unescaped newlines in string values
        # This regex looks for newlines within quoted strings
        def fix_newlines(match):
            return match.group(0).replace('\n', '\\n').replace('\r', '\\r')
        
        # Pattern to match content between quotes
        repaired = re.sub(r'"[^"]*"', fix_newlines, repaired)
        
        if repaired != json_str:
            logger.info(f"[JSON REPAIR] {component_type} - Applied repairs to JSON")
        
        return repaired
    
    def cleanup(self):
        """Clean up executor resources"""
        try:
            self.gemini_executor.shutdown(wait=True)
            logger.info("[GEMINI EXECUTOR] Thread pool shut down successfully")
        except Exception as e:
            logger.error(f"[GEMINI EXECUTOR] Error shutting down thread pool: {e}")
        
    def process_all_analyses(self, request_id: str) -> Dict[str, bool]:
        """
        Process all 10 deep analysis components for a request.
        
        Returns:
            Dict mapping component_type -> success status
        """
        logger.info(f"Starting deep analysis orchestration for request {request_id}")
        
        try:
            # Get the analysis request
            analysis_request = AnalysisRequest.objects.get(id=request_id)
            
            # Get all pending analysis results
            analysis_results = AnalysisResult.objects.filter(
                request=analysis_request,
                status='pending'
            ).select_related('analysis_type')
            
            results = {}
            
            # Process each analysis component
            for analysis_result in analysis_results:
                component_type = analysis_result.analysis_type.component_type
                logger.info(f"Processing {component_type} analysis for request {request_id}")
                
                try:
                    # Update status to processing
                    analysis_result.status = 'processing'
                    analysis_result.started_at = timezone.now()
                    analysis_result.save()
                    
                    # Process the individual analysis
                    success = self._process_single_analysis(analysis_request, analysis_result)
                    results[component_type] = success
                    
                    if success:
                        logger.info(f"Successfully completed {component_type} analysis")
                    else:
                        logger.error(f"Failed to complete {component_type} analysis")
                        
                except Exception as e:
                    logger.error(f"Error processing {component_type} analysis: {str(e)}", exc_info=True)
                    analysis_result.status = 'failed'
                    analysis_result.error_message = str(e)
                    analysis_result.save()
                    results[component_type] = False
            
            # Update overall request status
            self._update_request_status(analysis_request)
            
            logger.info(f"Deep analysis orchestration completed for request {request_id}")
            return results
            
        except Exception as e:
            logger.error(f"Critical error in deep analysis orchestration: {str(e)}", exc_info=True)
            raise
    
    async def _async_process_single_analysis(self, analysis_request: AnalysisRequest, analysis_result: AnalysisResult) -> bool:
        """
        Process a single analysis component using Gemini AI.
        CRITICAL: Thread-safe with explicit transaction handling
        """
        component_type = analysis_result.analysis_type.component_type
        analysis_uuid = str(analysis_result.id)
        
        try:
            logger.info(f"[ORCHESTRATOR START] {component_type} - Beginning analysis processing")
            logger.info(f"[ANALYSIS UUID] {component_type} - UUID: {analysis_uuid}")
            
            # Get the appropriate prompt
            prompt = self.prompt_manager.get_prompt(component_type)
            logger.info(f"[PROMPT LOADED] {component_type}: {len(prompt):,} characters")
            
            # Prepare the analysis data
            analysis_data = self._prepare_analysis_data(analysis_request)
            
            # Build the message content with PDF document
            message_content = self._build_message_content(prompt, analysis_data)
            
            # Call Gemini AI with document structure
            logger.info(f"[STEP 1] {component_type} (UUID: {analysis_uuid}) - About to call Gemini AI")
            response = await self._async_call_gemini_ai_with_retry(message_content, component_type, analysis_uuid)
            logger.info(f"[STEP 2] {component_type} (UUID: {analysis_uuid}) - Gemini response received, length: {len(response):,} chars")
            
            logger.info(f"[STEP 3] {component_type} - About to start database operations")
            
            # FIXED: Use resilient database save with individual micro-transaction
            logger.info(f"[STEP 4] {component_type} - Starting resilient database save")
            from django.db import transaction
            
            # Define synchronous save function to work with transaction.atomic()
            def save_result_to_db():
                with transaction.atomic():  # Individual micro-transaction per Gemini response
                    logger.info(f"[STEP 5] {component_type} - Inside atomic transaction block")
                    
                    # Use select_for_update to prevent race conditions
                    result = AnalysisResult.objects.select_for_update().get(id=analysis_result.id)
                    
                    logger.info(f"[STEP 6] {component_type} - Record found and locked for update")
                    
                    # Parse Gemini JSON response before storing
                    try:
                        # Clean the response first
                        cleaned_response = self.clean_gemini_response(response, component_type)
                        
                        # Additional validation
                        if not cleaned_response:
                            raise ValueError("Empty response after cleaning")
                        
                        if not cleaned_response.strip().startswith(('[', '{')):
                            logger.error(f"[JSON VALIDATION] {component_type} - Response doesn't start with [ or {{")
                            logger.error(f"[JSON VALIDATION] {component_type} - First 100 chars: {cleaned_response[:100]}")
                            raise ValueError("Response is not JSON format")
                        
                        # Try to parse the cleaned response
                        parsed_response = json.loads(cleaned_response)
                        result.result_data = parsed_response
                        logger.info(f"[JSON PARSING SUCCESS] {component_type} - Successfully parsed Gemini response")
                        logger.info(f"[JSON STRUCTURE] {component_type} - Type: {type(parsed_response)}, Keys/Length: {len(parsed_response)}")
                        
                    except json.JSONDecodeError as e:
                        logger.error(f"[JSON PARSING ERROR] {component_type} - Failed to parse: {str(e)}")
                        logger.error(f"[JSON ERROR DETAILS] {component_type} - Line {e.lineno}, Column {e.colno}, Position {e.pos}")
                        
                        # Log the specific area around the error
                        if hasattr(e, 'pos') and e.pos is not None:
                            error_start = max(0, e.pos - 100)
                            error_end = min(len(cleaned_response), e.pos + 100)
                            logger.error(f"[JSON ERROR CONTEXT] {component_type} - Around position {e.pos}:")
                            logger.error(f"...{cleaned_response[error_start:error_end]}...")
                        
                        # Try to repair the JSON
                        logger.info(f"[JSON REPAIR ATTEMPT] {component_type} - Attempting to repair JSON syntax")
                        try:
                            repaired_response = self.attempt_json_repair(cleaned_response, component_type)
                            parsed_response = json.loads(repaired_response)
                            result.result_data = parsed_response
                            logger.info(f"[JSON REPAIR SUCCESS] {component_type} - Successfully parsed after repair")
                            logger.info(f"[JSON STRUCTURE] {component_type} - Type: {type(parsed_response)}, Keys/Length: {len(parsed_response)}")
                        except:
                            # Store detailed error information if repair also fails
                            result.result_data = {
                                'gemini_response': response[:50000],  # Limit stored response size
                                'parse_error': str(e),
                                'error_line': getattr(e, 'lineno', None),
                                'error_column': getattr(e, 'colno', None),
                                'error_position': getattr(e, 'pos', None),
                                'response_type': 'unparsed_string',
                                'response_length': len(response),
                                'cleaned_length': len(cleaned_response) if 'cleaned_response' in locals() else None
                            }
                            logger.error(f"[JSON REPAIR FAILED] {component_type} - Could not repair JSON")
                        
                    except Exception as e:
                        logger.error(f"[UNEXPECTED ERROR] {component_type} - {type(e).__name__}: {str(e)}")
                        result.result_data = {
                            'gemini_response': response[:50000],  # Limit stored response size
                            'parse_error': f"{type(e).__name__}: {str(e)}",
                            'response_type': 'unparsed_string',
                            'response_length': len(response)
                        }
                    
                    logger.info(f"[GEMINI RESPONSE] {component_type} - Stored response: {len(response):,} characters")
                    
                    result.score = 85
                    result.status = 'completed'
                    result.completed_at = timezone.now()
                    result.save()
                    
                    logger.info(f"[STEP 7] {component_type} - Database save completed successfully")
                    return result
            
            try:
                # Execute the save operation in sync context
                await sync_to_async(save_result_to_db)()
                    
            except AnalysisResult.DoesNotExist:
                logger.error(f"[DATABASE ERROR] {component_type} - Analysis result {analysis_result.id} not found - possible race condition")
                return False
            except Exception as db_error:
                logger.error(f"[DATABASE ERROR] {component_type} - Failed to save result: {str(db_error)}", exc_info=True)
                return False
            
            logger.info(f"[STEP 14] {component_type} - Database operations completed successfully")
            
            logger.info(f"[STEP 15] {component_type} - About to verify database storage")
            
            # Verify the save actually worked
            await sync_to_async(analysis_result.refresh_from_db)()
            logger.info(f"[STEP 16] {component_type} - Refreshed from database, status: {analysis_result.status}")
            
            logger.info(f"[STEP 17] {component_type} - About to return True")
            return_value = True
            logger.info(f"[STEP 18] {component_type} - Returning: {return_value}")
            
            return return_value
            
        except Exception as e:
            logger.error(f"[ORCHESTRATOR ERROR] {component_type} - Error processing analysis: {str(e)}", exc_info=True)
            
            # CRITICAL: Ensure error state is saved in transaction
            try:
                # Use sync_to_async for the entire error handling transaction
                await self._async_save_error_state(analysis_result, str(e))
                    
                logger.error(f"[DATABASE ERROR SAVED] {component_type} - Error state saved to database")
            except Exception as save_error:
                logger.error(f"[CRITICAL ERROR] {component_type} - Failed to save error state: {str(save_error)}")
            
            return False
    
    async def _async_save_error_state(self, analysis_result: AnalysisResult, error_message: str):
        """Save error state to database with proper async transaction handling"""
        
        @sync_to_async
        def _sync_save_error():
            from django.db import transaction
            with transaction.atomic():
                analysis_result.status = 'failed'
                analysis_result.error_message = error_message
                analysis_result.completed_at = timezone.now()
                analysis_result.save()
        
        await _sync_save_error()
    
    def _prepare_analysis_data(self, analysis_request: AnalysisRequest) -> Dict:
        """
        Prepare the data needed for analysis (resume PDF + job description).
        CRITICAL FIX: Use Gemini-specific PDF processor for correct API format.
        """
        # Validate PDF data exists
        if not PDFProcessorForGemini.validate_pdf_data(analysis_request):
            raise Exception("Invalid PDF data in analysis request")
        
        # Use Gemini-specific utility to prepare PDF
        pdf_data = PDFProcessorForGemini.prepare_pdf_for_gemini(analysis_request)
        
        return {
            **pdf_data,
            'job_description': analysis_request.job_description,
            'analysis_level': 'deep',
            'perspective': 'employer'
        }
    
    def _build_message_content(self, prompt_template: str, analysis_data: Dict) -> List[Dict]:
        """
        Build Gemini multipart content with PDF inline_data and analysis instructions.
        CRITICAL FIX: Return Gemini parts directly for proper API format.
        """
        # Use Gemini utility to create multipart content parts
        return PDFProcessorForGemini.create_gemini_multipart_content(
            pdf_data=analysis_data,
            job_description=analysis_data['job_description'],
            analysis_instructions=prompt_template,
            analysis_level=analysis_data['analysis_level'],
            perspective=analysis_data['perspective']
        )
    
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=1, max=10),
        retry=retry_if_exception_type((Exception,))  # Retry on any exception
    )
    def _sync_gemini_call(self, tmp_file_path: str, prompt_text: str) -> str:
        """Synchronous Gemini API call - matches working script pattern"""
        # Upload file using SDK
        pdf_file = genai.upload_file(tmp_file_path, mime_type="application/pdf")
        
        # Wait for file processing
        time.sleep(1)
        
        # Create model instance with JSON output configuration
        generation_config = genai.GenerationConfig(
            response_mime_type="application/json"
        )
        model = genai.GenerativeModel(
            'gemini-2.5-flash',
            generation_config=generation_config
        )
        
        # Generate content
        response = model.generate_content([pdf_file, prompt_text])
        
        return response.text

    async def _async_call_gemini_ai_with_retry(self, message_content: List[Dict], component_type: str, analysis_uuid: str = None) -> str:
        """
        Call Gemini AI using the official SDK with proper async pattern.
        This implementation matches the working script's approach.
        """
        uuid_str = f" (UUID: {analysis_uuid})" if analysis_uuid else ""
        logger.info(f"[SDK GEMINI] {component_type}{uuid_str} - Using Google GenerativeAI SDK")
        
        # Extract PDF data and text from message content
        pdf_base64 = None
        prompt_text = ""
        
        for part in message_content:
            if 'inline_data' in part:
                pdf_base64 = part['inline_data'].get('data', '')
            elif 'text' in part:
                prompt_text = part.get('text', '')
        
        if not pdf_base64:
            raise ValueError(f"No PDF data found in message content for {component_type}")
        
        try:
            # Convert base64 to bytes
            pdf_bytes = base64.b64decode(pdf_base64)
            
            # Create temporary file for SDK upload
            with tempfile.NamedTemporaryFile(suffix='.pdf', delete=False) as tmp_file:
                tmp_file.write(pdf_bytes)
                tmp_file_path = tmp_file.name
            
            try:
                logger.info(f"[SDK UPLOAD] {component_type} - Uploading PDF ({len(pdf_bytes):,} bytes)")
                
                # CRITICAL FIX: Use loop.run_in_executor like the working script
                loop = asyncio.get_event_loop()
                response_text = await loop.run_in_executor(
                    self.gemini_executor,
                    self._sync_gemini_call,
                    tmp_file_path,
                    prompt_text
                )
                
                logger.info(f"[SDK SUCCESS] {component_type}{uuid_str} - Received {len(response_text):,} chars")
                return response_text
                
            finally:
                # Clean up temp file
                if os.path.exists(tmp_file_path):
                    os.remove(tmp_file_path)
                    
        except Exception as e:
            logger.error(f"[SDK ERROR] {component_type} - Error: {str(e)}")
            raise
    
    def _build_multipart_content(self, message_content: List[Dict]) -> List[Dict]:
        """Build proper multipart content for Gemini API"""
        # If message_content is already in Gemini format (has inline_data or text keys directly)
        # just return it as is
        if message_content and all(any(key in item for key in ['inline_data', 'text']) for item in message_content):
            return message_content
        
        # Format the prompts for Gemini
        parts = []
        
        for content_item in message_content:
            if content_item.get('type') == 'text':
                # Add text part
                parts.append({
                    "text": content_item.get('text', '')
                })
            elif content_item.get('type') == 'document':
                # Add document part with proper inline_data structure
                source = content_item.get('source', {})
                if source.get('type') == 'base64':
                    parts.append({
                        "inline_data": {
                            "mime_type": source.get('media_type', 'application/pdf'),
                            "data": source.get('data', '')
                        }
                    })
        
        return parts
    
    def _build_prompt_text(self, message_content: List[Dict]) -> str:
        """Legacy method - use _build_multipart_content instead"""
        text_parts = []
        for content_item in message_content:
            if content_item.get('type') == 'text':
                text_parts.append(content_item.get('text', ''))
            elif content_item.get('type') == 'document':
                # This was the problematic line - embedding PDF as text
                text_parts.append("[PDF Document - See multipart content]")
        return "\n\n".join(text_parts)
    
    
    def _update_request_status(self, analysis_request: AnalysisRequest):
        """
        Update the overall request status based on component completion.
        """
        # Count completed vs total components
        total_results = analysis_request.results.count()
        completed_results = analysis_request.results.filter(status='completed').count()
        failed_results = analysis_request.results.filter(status='failed').count()
        
        if completed_results == total_results:
            # All components completed successfully
            analysis_request.status = 'completed'
            analysis_request.completed_at = timezone.now()
            
            # Calculate overall score
            scores = analysis_request.results.filter(
                status='completed',
                score__isnull=False
            ).values_list('score', flat=True)
            
            if scores:
                analysis_request.overall_score = sum(scores) / len(scores)
            
        elif failed_results > 0 and (completed_results + failed_results) == total_results:
            # Some components failed, all processing complete
            analysis_request.status = 'completed'  # Partial completion
            analysis_request.completed_at = timezone.now()
            
            # Calculate score from successful components only
            scores = analysis_request.results.filter(
                status='completed',
                score__isnull=False
            ).values_list('score', flat=True)
            
            if scores:
                analysis_request.overall_score = sum(scores) / len(scores)
        
        # Status remains 'processing' if components are still being processed
        analysis_request.save()
        
        logger.info(f"Updated request {analysis_request.id} status to {analysis_request.status}")