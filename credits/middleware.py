import time
import logging
from django.utils import timezone
from django.conf import settings

from .models import CreditReservation
from .services import CreditService

logger = logging.getLogger(__name__)

class ExpiredReservationsMiddleware:
    """
    Middleware to periodically check for and process expired reservations.
    This avoids the need for a separate cron job or celery task in simple deployments.
    For production environments, using a scheduled task is recommended instead.
    """
    
    def __init__(self, get_response):
        self.get_response = get_response
        self.last_check_time = time.time()
        self.check_interval = getattr(settings, 'EXPIRED_RESERVATION_CHECK_INTERVAL', 300)  # 5 minutes default
    
    def __call__(self, request):
        # Only check periodically to avoid performance impact
        current_time = time.time()
        if current_time - self.last_check_time > self.check_interval:
            self.process_expired_reservations()
            self.last_check_time = current_time
        
        return self.get_response(request)
    
    def process_expired_reservations(self):
        """Process expired reservations in small batches with optimized performance"""
        from threading import Thread
        from .utils import batch_process_expired_reservations
        
        try:
            # Count expired reservations with a fast count query
            now = timezone.now()
            expired_count = CreditReservation.objects.filter(
                status='pending',
                expires_at__lt=now
            ).count()
            
            if expired_count > 0:
                logger.info(f"Found {expired_count} expired credit reservations to process")
                
                # For small numbers, process immediately
                if expired_count <= 5:
                    processed = batch_process_expired_reservations(batch_size=5)
                    logger.info(f"Processed {processed} expired credit reservations")
                else:
                    # For larger numbers, process in a background thread to avoid blocking requests
                    thread = Thread(target=self._background_process_expired_reservations)
                    thread.daemon = True  # Allow the thread to exit when the main process exits
                    thread.start()
                    logger.info(f"Started background processing of {expired_count} expired reservations")
        except Exception as e:
            # Log but don't stop request processing
            logger.error(f"Error processing expired reservations: {str(e)}", exc_info=True)
            
    def _background_process_expired_reservations(self):
        """Process reservations in a background thread"""
        from .utils import batch_process_expired_reservations
        
        try:
            # Process in batches to avoid long database transactions
            batch_size = 50
            processed = batch_process_expired_reservations(batch_size=batch_size)
            logger.info(f"Background thread processed {processed} expired credit reservations")
        except Exception as e:
            logger.error(f"Error in background processing of expired reservations: {str(e)}", exc_info=True)