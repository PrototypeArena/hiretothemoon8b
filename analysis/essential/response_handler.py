# ==============================================================
# FILE: analysis/essential/response_handler.py
# SIMPLIFIED VERSION - NO SCORE EXTRACTION
# ==============================================================

import json
import logging
from django.utils import timezone
from django.db import transaction

logger = logging.getLogger(__name__)


class EssentialResponseHandler:
    """
    Handler class for processing Gemini API responses for essential analysis.
    """

    @staticmethod
    def process_response(response, analysis_request, analysis_result):

        logger.info(f"PROCESSING CLAUDE RESPONSE for analysis {analysis_request.id}")
        try:
            with transaction.atomic():
                # Extract response text from Claude response
                if hasattr(response, 'content') and response.content:
                    # Claude returns content as a list of content blocks
                    response_text = ""
                    for content_block in response.content:
                        if hasattr(content_block, 'text'):
                            response_text += content_block.text
                        else:
                            response_text += str(content_block)
                elif hasattr(response, 'text'):
                    response_text = response.text
                else:
                    response_text = str(response)

                # Try to parse as JSON
                try:
                    result_data = json.loads(response_text)
                except json.JSONDecodeError:
                    # If not JSON, create structured response
                    result_data = {
                        'analysis': response_text,
                        'raw_response': response_text,
                        'is_structured': False
                    }

                # Calculate processing time
                processing_time = None
                if analysis_result.started_at:
                    processing_time = (timezone.now() - analysis_result.started_at).total_seconds()

                # Update analysis result - save JSON response as-is
                analysis_result.result_data = result_data
                analysis_result.score = None  # No score extraction
                analysis_result.status = 'completed'
                analysis_result.progress = 1.0
                analysis_result.completed_at = timezone.now()
                analysis_result.processing_time = processing_time
                analysis_result.save(update_fields=[
                    'result_data', 'score', 'status', 'progress',
                    'completed_at', 'processing_time'
                ])

                # Update analysis request
                analysis_request.overall_score = None  # No score extraction
                analysis_request.summary = None  # No summary extraction
                analysis_request.status = 'completed'
                analysis_request.completed_at = timezone.now()
                analysis_request.save(update_fields=[
                    'overall_score', 'summary', 'status', 'completed_at'
                ])

                logger.info(f" RESPONSE PROCESSING COMPLETED for analysis {analysis_request.id}")
                logger.info(f" ANALYSIS STATUS: {analysis_request.status}")
                logger.info(f" RESULT STATUS: {analysis_result.status}")

                return {
                    'request_id': str(analysis_request.id),
                    'result_id': str(analysis_result.id),
                    'result_data': result_data,
                    'processing_time': processing_time,
                    'status': 'completed'
                }

        except Exception as e:
            logger.error(f"Error processing essential analysis response: {str(e)}", exc_info=True)

            # Update status to failed
            with transaction.atomic():
                analysis_result.status = 'failed'
                analysis_result.error_message = str(e)
                analysis_result.completed_at = timezone.now()
                analysis_result.save(update_fields=['status', 'error_message', 'completed_at'])

                analysis_request.status = 'failed'
                analysis_request.error_message = str(e)
                analysis_request.completed_at = timezone.now()
                analysis_request.save(update_fields=['status', 'error_message', 'completed_at'])

            raise