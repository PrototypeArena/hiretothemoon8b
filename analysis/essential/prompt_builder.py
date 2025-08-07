import logging
import importlib.util
from .config import ESSENTIAL_CONFIG

logger = logging.getLogger(__name__)


class EssentialPromptBuilder:
    """
    Builder class for creating essential analysis prompts.
    """

    @staticmethod
    def build_prompt(job_description, perspective):
        """
        Build the complete prompt for essential analysis.

        Args:
            job_description: Job description text
            perspective: 'candidate' or 'employer'

        Returns:
            dict: Contains formatted_prompt and metadata
        """
        try:
            # Load the appropriate prompt template
            prompt_content = EssentialPromptBuilder._load_prompt_template(perspective)

            # Format the XML structure
            formatted_prompt = EssentialPromptBuilder._format_xml_prompt(
                job_description=job_description,
                system_prompt=prompt_content
            )

            return {
                'formatted_prompt': formatted_prompt,
                'perspective': perspective,
                'prompt_template_path': ESSENTIAL_CONFIG[f'{perspective.upper()}_PROMPT_PATH']
            }

        except Exception as e:
            logger.error(f"Error building essential prompt: {str(e)}", exc_info=True)
            raise

    @staticmethod
    def _load_prompt_template(perspective):
        """
        Load prompt content from the appropriate .py file.

        Args:
            perspective: 'candidate' or 'employer'

        Returns:
            str: Prompt content
        """
        try:
            prompt_path = ESSENTIAL_CONFIG[f'{perspective.upper()}_PROMPT_PATH']

            # Load the module dynamically
            spec = importlib.util.spec_from_file_location("prompt_module", prompt_path)
            prompt_module = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(prompt_module)

            # Try to get prompt content from common variable names
            for attr_name in ['PROMPT', 'prompt', 'SYSTEM_PROMPT', 'system_prompt', 'ESSENTIAL_PROMPT']:
                if hasattr(prompt_module, attr_name):
                    return getattr(prompt_module, attr_name)

            # If no standard attribute found, read the file content directly
            with open(prompt_path, 'r', encoding='utf-8') as f:
                content = f.read()
                # Extract string content between quotes if it's a Python file
                # This is a simple extraction - could be improved
                lines = content.split('\n')
                prompt_lines = []
                in_string = False
                for line in lines:
                    if '"""' in line or "'''" in line:
                        in_string = not in_string
                        continue
                    if in_string:
                        prompt_lines.append(line)

                if prompt_lines:
                    return '\n'.join(prompt_lines)
                else:
                    return content

        except Exception as e:
            logger.error(f"Error loading prompt template for {perspective}: {str(e)}")
            raise Exception(f"Could not load prompt template for {perspective} perspective")

    @staticmethod
    def _format_xml_prompt(job_description, system_prompt):
        """
        Format the complete prompt with XML structure.

        Args:
            job_description: Job description text
            system_prompt: System prompt content

        Returns:
            str: Formatted XML prompt
        """
        xml_prompt = f"""<job_description>
{job_description.strip()}
</job_description>

<system_prompt>
{system_prompt.strip()}
</system_prompt>"""

        return xml_prompt