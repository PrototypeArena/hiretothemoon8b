"""
Input Combiner for merging resume, job description, and prompt content.
"""
import logging
import base64
from typing import Optional, Dict, Any
from pathlib import Path

logger = logging.getLogger(__name__)


class InputCombiner:
    """
    Combines resume PDF, job description, and prompt into multipart format for Gemini.
    """
    
    @staticmethod
    def combine_multipart(resume_pdf_path: str, job_description: str, prompt_content: str) -> Dict[str, Any]:
        """
        Prepare multipart content for Gemini API with PDF file and XML-wrapped text.
        
        Args:
            resume_pdf_path: Path to the PDF file on disk
            job_description: Job description text to wrap in XML
            prompt_content: Prompt content to wrap in XML
            
        Returns:
            dict: Contains parts for multipart request
                - 'parts': List of content parts for Gemini API
                - 'pdf_path': Path to PDF file for reference
        """
        # Validate inputs
        if not prompt_content:
            raise ValueError("Prompt content cannot be empty")
        
        if not job_description:
            raise ValueError("Job description cannot be empty")
        
        if not resume_pdf_path:
            raise ValueError("Resume PDF path cannot be empty")
        
        # Check if PDF file exists
        pdf_path = Path(resume_pdf_path)
        if not pdf_path.exists():
            raise FileNotFoundError(f"Resume PDF file not found: {resume_pdf_path}")
        
        # Read PDF binary data
        try:
            with open(pdf_path, 'rb') as f:
                pdf_data = f.read()
        except Exception as e:
            raise IOError(f"Error reading PDF file: {str(e)}")
        
        # Wrap content in XML tags
        job_description_xml = f"<job_description>\n{job_description}\n</job_description>"
        system_prompt_xml = f"<system_prompt>\n{prompt_content}\n</system_prompt>"
        
        # Create multipart structure for Gemini API
        parts = [
            # PDF file part
            {
                'inline_data': {
                    'mime_type': 'application/pdf',
                    'data': base64.b64encode(pdf_data).decode('utf-8')
                }
            },
            # Job description XML part
            {
                'text': job_description_xml
            },
            # System prompt XML part
            {
                'text': system_prompt_xml
            }
        ]
        
        # Log statistics
        logger.info(
            f"Created multipart content: "
            f"PDF size={len(pdf_data)} bytes, "
            f"JD length={len(job_description)} chars, "
            f"Prompt length={len(prompt_content)} chars"
        )
        
        return {
            'parts': parts,
            'pdf_path': str(resume_pdf_path),
            'pdf_size': len(pdf_data)
        }
    
    @staticmethod
    def combine(resume: str, job_description: str, prompt_content: str, 
                include_instruction_footer: bool = True) -> str:
        """
        Text-based combination for Deep Analysis.
        Essential Analysis uses combine_multipart() instead.
        """
        # Validate inputs
        if not prompt_content:
            raise ValueError("Prompt content cannot be empty")
        
        if not resume:
            raise ValueError("Resume content cannot be empty")
        
        if not job_description:
            raise ValueError("Job description cannot be empty")
        
        # Build the combined input
        parts = [
            # Prompt instructions first
            prompt_content.strip(),
            "",  # Empty line
            # Resume section
            "=== RESUME ===",
            resume.strip(),
            "",  # Empty line
            # Job description section
            "=== JOB DESCRIPTION ===",
            job_description.strip()
        ]
        
        # Add instruction footer if requested
        if include_instruction_footer:
            parts.append("\nPlease process this analysis according to the instructions provided above.")
        
        # Join all parts with newlines
        combined = "\n".join(parts)
        
        # Log statistics
        logger.debug(
            f"Combined input created: "
            f"prompt={len(prompt_content)} chars, "
            f"resume={len(resume)} chars, "
            f"jd={len(job_description)} chars, "
            f"total={len(combined)} chars"
        )
        
        return combined
    
    @staticmethod
    def combine_multipart_with_metadata(resume_pdf_path: str, job_description: str, 
                                      prompt_content: str, resume_metadata: Optional[dict] = None) -> Dict[str, Any]:
        """
        Combine multipart inputs with additional metadata about the resume.
        
        Args:
            resume_pdf_path: Path to the PDF file
            job_description: Job description text
            prompt_content: The prompt instructions
            resume_metadata: Optional metadata about the resume (page count, file size, etc.)
            
        Returns:
            dict: Multipart content with metadata
        """
        # Start with basic multipart combination
        result = InputCombiner.combine_multipart(
            resume_pdf_path=resume_pdf_path,
            job_description=job_description,
            prompt_content=prompt_content
        )
        
        # Add metadata to the result
        if resume_metadata:
            result['metadata'] = resume_metadata
            
            # Add metadata as an additional text part if needed
            metadata_text = "Resume Metadata:\n"
            if 'page_count' in resume_metadata:
                metadata_text += f"Pages: {resume_metadata['page_count']}\n"
            if 'file_size' in resume_metadata:
                size_mb = resume_metadata['file_size'] / (1024 * 1024)
                metadata_text += f"File Size: {size_mb:.2f} MB\n"
            if 'file_name' in resume_metadata:
                metadata_text += f"File Name: {resume_metadata['file_name']}\n"
            
            # Add metadata as a separate text part
            result['parts'].append({'text': metadata_text})
        
        return result
    
    @staticmethod
    def validate_input_sizes(resume: str, job_description: str, prompt_content: str,
                            max_total_chars: int = 500000) -> bool:
        """
        Validate that combined input sizes are within acceptable limits.
        
        Args:
            resume: Resume text
            job_description: Job description text
            prompt_content: Prompt content
            max_total_chars: Maximum allowed total characters
            
        Returns:
            bool: True if valid
            
        Raises:
            ValueError: If sizes exceed limits
        """
        total_size = len(resume) + len(job_description) + len(prompt_content)
        
        if total_size > max_total_chars:
            raise ValueError(
                f"Combined input size ({total_size} chars) exceeds maximum "
                f"allowed size ({max_total_chars} chars). "
                f"Resume: {len(resume)} chars, "
                f"JD: {len(job_description)} chars, "
                f"Prompt: {len(prompt_content)} chars"
            )
        
        # Check individual components
        if len(prompt_content) > 100000:
            logger.warning(f"Prompt content is very large: {len(prompt_content)} chars")
        
        if len(resume) > 50000:
            logger.warning(f"Resume content is very large: {len(resume)} chars")
        
        if len(job_description) > 20000:
            logger.warning(f"Job description is very large: {len(job_description)} chars")
        
        return True
    
    @staticmethod
    def create_error_prompt(error_message: str, component_type: str) -> str:
        """
        Create a prompt for handling errors gracefully.
        
        Args:
            error_message: The error that occurred
            component_type: The component that failed
            
        Returns:
            str: Error handling prompt
        """
        return f"""
An error occurred while processing the {component_type} analysis component.

Error: {error_message}

Please provide a graceful fallback response that:
1. Acknowledges the limitation
2. Provides any partial insights that can be determined
3. Suggests alternative approaches or manual review areas
4. Maintains a professional and helpful tone

Generate a structured response that fits the expected format for the {component_type} component.
"""