"""
Gemini Session Manager for maintaining persistent API sessions during analysis.
"""
import uuid
import time
import logging
from typing import Dict, Any, Optional
import google.generativeai as genai
from google.generativeai.types import GenerationConfig
from django.conf import settings

logger = logging.getLogger(__name__)

# Configure Gemini API
GEMINI_API_KEY = getattr(settings, 'GEMINI_API_KEY', "AIzaSyBndrC9CbuZuMSa2EDuhxg0jAdZUnkzL_E")
genai.configure(api_key=GEMINI_API_KEY)


class GeminiSession:
    """
    Represents a single Gemini processing session for multiple prompts.
    """
    
    def __init__(self, model_name: str, temperature: float, session_id: str):
        """
        Initialize a new Gemini session.
        
        Args:
            model_name: The Gemini model to use
            temperature: Temperature setting for generation
            session_id: Unique identifier for this session
        """
        self.model_name = model_name
        self.temperature = temperature
        self.session_id = session_id
        self.model = genai.GenerativeModel(
            model_name=model_name,
            generation_config=GenerationConfig(
                temperature=temperature,
                top_p=0.95,
                top_k=40,
            )
        )
        self.request_count = 0
        self.total_tokens = 0
        self.start_time = time.time()
        self.component_timings = {}
        
        logger.info(f"Initialized Gemini session {session_id} with model {model_name}")
    
    def process_multipart(self, multipart_content: Dict[str, Any], component_type: str, response_schema: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Process multipart content (PDF + text) through Gemini.
        
        Args:
            multipart_content: Dict containing 'parts' list with PDF and text content
            component_type: The type of component being analyzed
            response_schema: Optional JSON schema for structured output
            
        Returns:
            dict: The processed response with metadata
        """
        component_start_time = time.time()
        self.request_count += 1
        
        try:
            # Extract parts from multipart content
            parts = multipart_content.get('parts', [])
            
            # Generate content with multipart
            if response_schema:
                response = self.model.generate_content(
                    parts,
                    response_schema=response_schema,
                    stream=False,
                )
            else:
                response = self.model.generate_content(
                    parts,
                    stream=False,
                )
            
            # Extract response (same as original process method)
            if not response or not hasattr(response, 'candidates') or not response.candidates:
                raise ValueError("Empty or invalid response from Gemini API")
            
            # Get the response content
            candidate = response.candidates[0]
            
            # Extract structured response if using schema
            if response_schema and hasattr(candidate.content.parts[0], 'function_call'):
                result_data = candidate.content.parts[0].function_call.args
            else:
                # Fallback to text response
                result_data = candidate.content.parts[0].text
            
            # Track token usage
            token_count = 0
            if hasattr(response, 'usage_metadata') and response.usage_metadata:
                token_count = response.usage_metadata.total_token_count
                self.total_tokens += token_count
            
            # Track component timing
            component_time = time.time() - component_start_time
            self.component_timings[component_type] = component_time
            
            logger.info(
                f"Processed {component_type} in {component_time:.2f}s "
                f"(tokens: {token_count})"
            )
            
            return {
                'result': result_data,
                'token_count': token_count,
                'processing_time': component_time,
                'session_id': self.session_id,
                'request_number': self.request_count
            }
            
        except Exception as e:
            logger.error(f"Error processing multipart content for {component_type}: {str(e)}", exc_info=True)
            raise
    
    def process(self, combined_input: str, component_type: str, response_schema: Optional[Dict] = None) -> Dict[str, Any]:
        """
        Process a single text prompt through Gemini (for Deep Analysis compatibility).
        
        Args:
            combined_input: The combined prompt + resume + job description
            component_type: The type of component being analyzed
            response_schema: Optional JSON schema for structured output
            
        Returns:
            dict: The processed response with metadata
        """
        component_start_time = time.time()
        self.request_count += 1
        
        try:
            # Generate content with or without schema
            if response_schema:
                response = self.model.generate_content(
                    combined_input,
                    response_schema=response_schema,
                    stream=False,
                )
            else:
                response = self.model.generate_content(
                    combined_input,
                    stream=False,
                )
            
            # Extract response
            if not response or not hasattr(response, 'candidates') or not response.candidates:
                raise ValueError("Empty or invalid response from Gemini API")
            
            # Get the response content
            candidate = response.candidates[0]
            
            # Extract structured response if using schema
            if response_schema and hasattr(candidate.content.parts[0], 'function_call'):
                result_data = candidate.content.parts[0].function_call.args
            else:
                # Fallback to text response
                result_data = candidate.content.parts[0].text
            
            # Track token usage
            token_count = 0
            if hasattr(response, 'usage_metadata') and response.usage_metadata:
                token_count = response.usage_metadata.total_token_count
                self.total_tokens += token_count
            
            # Calculate timing
            processing_time = time.time() - component_start_time
            self.component_timings[component_type] = processing_time
            
            logger.info(
                f"Session {self.session_id}: Processed {component_type} "
                f"in {processing_time:.2f}s using {token_count} tokens"
            )
            
            return {
                "result": result_data,
                "component_type": component_type,
                "token_count": token_count,
                "processing_time": processing_time,
                "session_id": self.session_id,
                "request_number": self.request_count
            }
            
        except Exception as e:
            logger.error(
                f"Session {self.session_id}: Error processing {component_type}: {str(e)}",
                exc_info=True
            )
            raise
    
    def get_session_stats(self) -> Dict[str, Any]:
        """
        Get statistics for the entire session.
        
        Returns:
            dict: Session statistics
        """
        total_time = time.time() - self.start_time
        
        return {
            "session_id": self.session_id,
            "model_name": self.model_name,
            "total_requests": self.request_count,
            "total_tokens": self.total_tokens,
            "total_time": total_time,
            "average_time_per_request": total_time / self.request_count if self.request_count > 0 else 0,
            "component_timings": self.component_timings,
            "temperature": self.temperature
        }


class GeminiSessionManager:
    """
    Manages persistent Gemini API sessions for sequential processing.
    """
    
    # Default configuration
    DEFAULT_MODEL = "gemini-2.0-flash-thinking-exp-01-21"  # Using Gemini 2.0 Flash Thinking Experimental
    DEFAULT_TEMPERATURE = 0.1
    
    @classmethod
    def create_session(cls, model_name: Optional[str] = None, temperature: Optional[float] = None) -> GeminiSession:
        """
        Create a new Gemini session for processing multiple prompts.
        
        Args:
            model_name: Optional model name (defaults to gemini-1.5-flash)
            temperature: Optional temperature (defaults to 0.1)
            
        Returns:
            GeminiSession: A new session instance
        """
        model_name = model_name or cls.DEFAULT_MODEL
        temperature = temperature if temperature is not None else cls.DEFAULT_TEMPERATURE
        session_id = str(uuid.uuid4())
        
        return GeminiSession(
            model_name=model_name,
            temperature=temperature,
            session_id=session_id
        )
    
    @classmethod
    def get_response_schema_for_component(cls, component_type: str, perspective: str) -> Optional[Dict]:
        """
        Get the appropriate response schema for a component and perspective.
        
        Args:
            component_type: The type of analysis component
            perspective: Either 'candidate' or 'employer'
            
        Returns:
            Optional[Dict]: JSON schema or None if not available
        """
        # Import schemas from existing GeminiClient
        try:
            from .gemini_client import GeminiClient
            schemas = GeminiClient.COMPONENT_SCHEMAS
            
            if component_type in schemas and perspective in schemas[component_type]:
                return schemas[component_type][perspective]
        except Exception as e:
            logger.warning(f"Could not load schema for {component_type}/{perspective}: {str(e)}")
        
        return None