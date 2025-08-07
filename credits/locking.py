import time
import logging
from functools import wraps
from contextlib import contextmanager
from django.core.cache import cache
from django.db import transaction

logger = logging.getLogger(__name__)

class CreditLockException(Exception):
    """Exception raised when a credit operation lock cannot be acquired."""
    pass


@contextmanager
def user_credit_lock(user_id, lock_name="credits", timeout=5, max_retries=3, retry_delay=0.2):
    """
    Context manager to acquire a lock for credit operations for a specific user.
    
    Args:
        user_id: The ID of the user
        lock_name: Name of the lock (defaults to "credits")
        timeout: Lock timeout in seconds
        max_retries: Maximum number of retries to acquire the lock
        retry_delay: Delay between retries in seconds
        
    Yields:
        True if lock was acquired
        
    Raises:
        CreditLockException: If lock couldn't be acquired after retries
    """
    lock_id = f"credit_lock:{lock_name}:{user_id}"
    acquired = False
    
    # Try to acquire the lock
    for attempt in range(max_retries):
        acquired = cache.add(lock_id, "locked", timeout)
        
        if acquired:
            break
            
        if attempt + 1 < max_retries:
            time.sleep(retry_delay)
    
    if not acquired:
        # Handle Redis connection issues gracefully
        try:
            # Check if Redis is available by performing a simple operation
            cache.get('test_redis_connection')
            # If we get here, Redis is available but we couldn't acquire the lock
            raise CreditLockException(f"Could not acquire lock for user {user_id} after {max_retries} attempts")
        except Exception as e:
            logger.warning(f"Redis connection error in user_credit_lock: {str(e)}")
            # Redis is not available, proceed without locking
            logger.warning(f"Proceeding without lock for user {user_id} due to Redis unavailability")
            acquired = True
    
    try:
        # Lock acquired (or skipped due to Redis unavailability)
        yield True
    finally:
        # Release the lock if we acquired it and Redis is available
        if acquired:
            try:
                cache.delete(lock_id)
            except Exception as e:
                # If Redis is down, we can't delete the lock, but that's okay
                logger.warning(f"Could not release lock for user {user_id}: {str(e)}")
                pass


def with_user_credit_lock(timeout=5, max_retries=3, retry_delay=0.2):
    """
    Decorator for functions that need to lock credit operations for a user.
    The decorated function must have a 'user' parameter or a 'user_id' parameter.
    
    Args:
        timeout: Lock timeout in seconds
        max_retries: Maximum number of retries to acquire the lock
        retry_delay: Delay between retries in seconds
    """
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            # Try to find user_id in args or kwargs
            user_id = None
            
            # Check if 'user' is in kwargs
            if 'user' in kwargs and kwargs['user'] is not None:
                user_id = getattr(kwargs['user'], 'id', None) or kwargs['user']
            
            # Check if 'user_id' is in kwargs
            elif 'user_id' in kwargs and kwargs['user_id'] is not None:
                user_id = kwargs['user_id']
            
            # Try to get from reservation_id if available
            elif 'reservation_id' in kwargs and kwargs['reservation_id'] is not None:
                from .models import CreditReservation
                try:
                    reservation = CreditReservation.objects.get(id=kwargs['reservation_id'])
                    user_id = reservation.user_id
                except CreditReservation.DoesNotExist:
                    # Special case for non-existent reservations during error handling
                    # Let's still proceed with a fallback locking mechanism
                    if func.__name__ == 'refund_reservation':
                        user_id = 'refund_fallback'
                    else:
                        pass
            
            if user_id is None:
                raise ValueError("Could not determine user_id from function arguments")
            
            # Use the lock context manager
            with user_credit_lock(user_id, timeout=timeout, max_retries=max_retries, retry_delay=retry_delay):
                with transaction.atomic():
                    return func(*args, **kwargs)
        
        return wrapper
    
    return decorator