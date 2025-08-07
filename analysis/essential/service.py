

# "C:\Users\AI Hero\PycharmProjects\hiretothemoonbackend\analysis\essential\__init__.py"
import logging
from django.db import transaction
from django.utils import timezone
from ..models import AnalysisRequest, AnalysisResult, AnalysisType
from .task import process_essential_analysis_direct
from .config import ESSENTIAL_CONFIG

logger = logging.getLogger(__name__)


class EssentialAnalysisService:
    """
    Service class for managing essential analysis requests.
    """

    @staticmethod
    def create_and_process_analysis(user, resume_file_path, job_description_text, perspective):
        """
        Create an essential analysis request and start processing.

        Args:
            user: User instance
            resume_file_path: Path to the resume PDF file in database
            job_description_text: Job description text content
            perspective: 'candidate' or 'employer'


        Returns:
            AnalysisRequest instance
        """
        try:
            with transaction.atomic():
                # Get or create the essential analysis type
                analysis_type = EssentialAnalysisService._get_or_create_analysis_type(perspective)

                # Create the analysis request - NO resume_text extraction
                analysis_request = AnalysisRequest.objects.create(
                    user=user,
                    analysis_level=ESSENTIAL_CONFIG['ANALYSIS_LEVEL'],
                    perspective=perspective,
                    resume_text=None,  # No text extraction for essential analysis
                    resume_file=resume_file_path,
                    job_description=job_description_text,
                    credit_cost=ESSENTIAL_CONFIG['CREDIT_COST'],
                    status='pending'
                )

                # Create the analysis result record
                analysis_result = AnalysisResult.objects.create(
                    request=analysis_request,
                    analysis_type=analysis_type,
                    status='pending',
                    progress=0.0
                )

                # Process analysis directly - NO CELERY
                try:
                    logger.info(f"Starting immediate analysis processing for request {analysis_request.id}")
                    
                    # Process the analysis immediately
                    result_data = process_essential_analysis_direct(analysis_request.id)
                    
                    logger.info(f"Completed immediate analysis processing for request {analysis_request.id}")

                except Exception as processing_error:
                    logger.error(f"Analysis processing failed: {str(processing_error)}")
                    # Analysis will be marked as failed in the processing function

                logger.info(f"Created essential analysis request {analysis_request.id} for user {user.id}")

                return analysis_request

        except Exception as e:
            logger.error(f"Error creating essential analysis: {str(e)}", exc_info=True)
            raise

    @staticmethod
    def create_and_process_analysis_database_storage(analysis_request):
        """
        DATABASE-ONLY STORAGE: Process an existing AnalysisRequest with binary data.
        
        Args:
            analysis_request: AnalysisRequest instance with binary data already stored
            
        Returns:
            AnalysisRequest instance
        """
        try:
            with transaction.atomic():
                # Get or create the essential analysis type
                analysis_type = EssentialAnalysisService._get_or_create_analysis_type(analysis_request.perspective)

                # Create the analysis result record
                analysis_result = AnalysisResult.objects.create(
                    request=analysis_request,
                    analysis_type=analysis_type,
                    status='pending',
                    progress=0.0
                )

                # Process analysis directly - NO CELERY
                try:
                    logger.info(f"Starting immediate analysis processing for request {analysis_request.id}")
                    
                    # Process the analysis immediately
                    result_data = process_essential_analysis_direct(analysis_request.id)
                    
                    logger.info(f"Completed immediate analysis processing for request {analysis_request.id}")

                except Exception as processing_error:
                    logger.error(f"Analysis processing failed: {str(processing_error)}")
                    # Analysis will be marked as failed in the processing function

                logger.info(f"Processing essential analysis request {analysis_request.id} with database-only storage")

                return analysis_request

        except Exception as e:
            logger.error(f"Error processing essential analysis: {str(e)}", exc_info=True)
            raise

    @staticmethod
    def _get_or_create_analysis_type(perspective):
        """
        Get or create the essential analysis type for the given perspective.
        """
        analysis_type, created = AnalysisType.objects.get_or_create(
            component_type=ESSENTIAL_CONFIG['COMPONENT_TYPE'],
            analysis_level=ESSENTIAL_CONFIG['ANALYSIS_LEVEL'],
            perspective=perspective,
            defaults={
                'name': f'Essential {perspective.title()} Analysis',
                'slug': f'essential-{perspective}-profile',
                'description': f'Comprehensive essential analysis from {perspective} perspective',
                'is_active': True,
                'credit_cost': ESSENTIAL_CONFIG['CREDIT_COST'],
                'prompt_template': ESSENTIAL_CONFIG[f'{perspective.upper()}_PROMPT_PATH']
            }
        )
        return analysis_type