import random
import string
import logging
import time
from datetime import datetime
from django.conf import settings
from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.utils.html import strip_tags
from django.utils import timezone

# Configure logging
logger = logging.getLogger('email.sending')

# Maximum number of retries for sending emails
MAX_RETRIES = 3
# Delay between retries in seconds (exponential backoff)
RETRY_DELAY = [1, 3, 7]

# Email sending statuses
EMAIL_SENT = 'sent'
EMAIL_FAILED = 'failed'


def generate_verification_code(length=6):
    """
    Generate a random numeric verification code
    """
    return ''.join(random.choices(string.digits, k=length))


def _send_email(subject, template_name, context, to_email, from_email=None, retry=True, reference_id=None):
    """
    Core function to send emails with proper error handling and retries
    
    Args:
        subject (str): Email subject
        template_name (str): Path to template file (without .html extension)
        context (dict): Context data for the template
        to_email (str): Recipient email address
        from_email (str, optional): Sender email address. Defaults to settings.DEFAULT_FROM_EMAIL.
        retry (bool, optional): Whether to retry on failure. Defaults to True.
        reference_id (str, optional): Unique identifier for tracking this email. Generated if not provided.
        
    Returns:
        dict: Result with status, message, error details if applicable, and reference_id for tracking
    """
    # Generate reference ID if not provided for tracking emails across systems
    if reference_id is None:
        reference_id = f"email_{int(time.time())}_{random.randint(1000, 9999)}"
    
    # Get sender email
    if from_email is None:
        from_email = settings.DEFAULT_FROM_EMAIL
    
    # Add common template variables
    context.update({
        'current_year': datetime.now().year,
        'timestamp': timezone.now(),
        'support_email': 'support@hiretothemoon.com',
        'help_url': 'https://hiretothemoon.com/help',
        'privacy_url': 'https://hiretothemoon.com/privacy',
        'unsubscribe_url': 'https://hiretothemoon.com/unsubscribe',
        'reference_id': reference_id  # Include reference ID in the email for customer service queries
    })
    
    # Validate email
    if not to_email or '@' not in to_email:
        error_msg = f"Invalid email address: {to_email}"
        logger.error(error_msg, extra={
            'reference_id': reference_id,
            'to_email': to_email,
            'template': template_name,
            'error_type': 'VALIDATION_ERROR'
        })
        return {
            'status': 'error',
            'message': 'Invalid email address',
            'error': error_msg,
            'reference_id': reference_id,
            'error_type': 'VALIDATION_ERROR'
        }
    
    # Build template path, ensuring it ends with .html
    if not template_name.endswith('.html'):
        template_path = f'emails/{template_name}.html'
    else:
        template_path = f'emails/{template_name}'
        
    # Start timing for performance monitoring
    start_time = time.time()
    
    # Render HTML content
    try:
        html_content = render_to_string(template_path, context)
        text_content = strip_tags(html_content)
    except Exception as e:
        error_msg = str(e)
        logger.error(f"Template rendering error: {error_msg}", extra={
            'reference_id': reference_id,
            'template': template_name,
            'error_type': 'TEMPLATE_ERROR',
            'context_keys': list(context.keys()) if context else []
        })
        return {
            'status': 'error',
            'message': 'Failed to render email template',
            'error': error_msg,
            'reference_id': reference_id,
            'error_type': 'TEMPLATE_ERROR'
        }
    
    # Create email message
    email = EmailMultiAlternatives(
        subject=subject,
        body=text_content,
        from_email=from_email,
        to=[to_email],
        headers={'X-Reference-ID': reference_id}  # Add reference ID in headers for tracking
    )
    email.attach_alternative(html_content, "text/html")
    
    # Send with retries if enabled
    retries = MAX_RETRIES if retry else 1
    
    for attempt in range(retries):
        try:
            email.send(fail_silently=False)
            # Calculate total time taken
            duration_ms = round((time.time() - start_time) * 1000)
            
            logger.info(f"Email sent successfully in {duration_ms}ms", extra={
                'reference_id': reference_id,
                'to_email': to_email,
                'subject': subject,
                'template': template_name,
                'duration_ms': duration_ms,
                'attempt': attempt + 1,
                'status': EMAIL_SENT
            })
            
            return {
                'status': 'success',
                'message': 'Email sent successfully',
                'reference_id': reference_id,
                'duration_ms': duration_ms
            }
        except Exception as e:
            error_msg = str(e)
            error_type = type(e).__name__
            
            # Classify error types for better monitoring and alerting
            if 'throttling' in error_msg.lower() or 'rate' in error_msg.lower():
                error_category = 'RATE_LIMIT'
            elif 'timeout' in error_msg.lower() or 'timed out' in error_msg.lower():
                error_category = 'TIMEOUT'
            elif 'auth' in error_msg.lower() or 'credential' in error_msg.lower():
                error_category = 'AUTH_ERROR'
            elif 'blacklist' in error_msg.lower() or 'blocked' in error_msg.lower():
                error_category = 'BLACKLISTED'
            elif 'quota' in error_msg.lower() or 'limit' in error_msg.lower():
                error_category = 'QUOTA_EXCEEDED'
            else:
                error_category = 'GENERAL_ERROR'
            
            logger.warning(f"Email sending failed (attempt {attempt+1}/{retries}): {error_msg}", extra={
                'reference_id': reference_id,
                'to_email': to_email,
                'subject': subject,
                'template': template_name,
                'error': error_msg,
                'error_type': error_type,
                'error_category': error_category,
                'attempt': attempt + 1
            })
            
            if attempt < retries - 1:
                # Wait before retrying with exponential backoff
                retry_delay = RETRY_DELAY[min(attempt, len(RETRY_DELAY)-1)]
                logger.info(f"Retrying in {retry_delay} seconds", extra={
                    'reference_id': reference_id,
                    'retry_delay': retry_delay,
                    'next_attempt': attempt + 2
                })
                time.sleep(retry_delay)
            else:
                # Final failure
                duration_ms = round((time.time() - start_time) * 1000)
                logger.error(f"Email sending failed after {retries} attempts: {error_msg}", extra={
                    'reference_id': reference_id,
                    'to_email': to_email,
                    'subject': subject,
                    'template': template_name,
                    'error': error_msg,
                    'error_type': error_type,
                    'error_category': error_category,
                    'duration_ms': duration_ms,
                    'status': EMAIL_FAILED
                })
                
                return {
                    'status': 'error',
                    'message': f'Failed to send email after {retries} attempts',
                    'error': error_msg,
                    'error_type': error_type,
                    'error_category': error_category,
                    'reference_id': reference_id,
                    'duration_ms': duration_ms
                }
    
    # This should not be reached, but just in case
    return {
        'status': 'error',
        'message': 'Unknown error occurred while sending email',
        'reference_id': reference_id
    }


def handle_email_response(email_result, user, action, ip_address=None, user_agent=None):
    """
    Centralized handling of email sending results with audit logging
    
    Args:
        email_result (dict): Result from _send_email function
        user: User model instance or user ID
        action (str): The action being performed (for audit logging)
        ip_address (str, optional): IP address for audit log
        user_agent (str, optional): User agent for audit log
        
    Returns:
        tuple: (success_bool, reference_id)
    """
    from audit.models import AuthAuditLog
    
    # If user is a string or ID, assume it's a user ID
    user_id = user if isinstance(user, (str, int)) else getattr(user, 'id', None)
    
    reference_id = email_result.get('reference_id', 'unknown')
    success = email_result.get('status') == 'success'
    
    # Log the email sending result in the audit log
    log_data = {
        'action': f'EMAIL_{action}',
        'status': 'SUCCESS' if success else 'FAILED',
        'ip_address': ip_address,
        'user_agent': user_agent,
        'details': {
            'reference_id': reference_id,
            'duration_ms': email_result.get('duration_ms'),
            'template': email_result.get('template')
        }
    }
    
    # Add error details if failed
    if not success:
        log_data['details'].update({
            'error': email_result.get('error'),
            'error_type': email_result.get('error_type'),
            'error_category': email_result.get('error_category')
        })
    
    # Create audit log with user if available
    if user_id:
        AuthAuditLog.objects.create(user_id=user_id, **log_data)
    else:
        AuthAuditLog.objects.create(**log_data)
    
    return success, reference_id


def send_verification_email(user_email, verification_code, user_id=None, ip_address=None, user_agent=None):
    """
    Send email verification code
    
    Args:
        user_email (str): Recipient email
        verification_code (str): The verification code to send
        user_id (str/int, optional): User ID for tracking
        ip_address (str, optional): IP address for audit log
        user_agent (str, optional): User agent for audit log
        
    Returns:
        dict: Result with status and message
    """
    subject = "Verify Your HireToTheMoon Account"
    context = {
        'verification_code': verification_code,
        'expiration_hours': 24
    }
    
    # Generate a reference ID that includes purpose and code length
    reference_id = f"verify_{int(time.time())}_{len(verification_code)}"
    
    email_result = _send_email(
        subject=subject,
        template_name='verification_email',
        context=context,
        to_email=user_email,
        reference_id=reference_id
    )
    
    # Handle and log the email result
    handle_email_response(email_result, user_id, 'VERIFICATION', ip_address, user_agent)
    
    return email_result


def send_password_reset_email(user_email, reset_code, user_id=None, ip_address=None, user_agent=None):
    """
    Send password reset code
    
    Args:
        user_email (str): Recipient email
        reset_code (str): The reset code to send
        user_id (str/int, optional): User ID for tracking
        ip_address (str, optional): IP address for audit log
        user_agent (str, optional): User agent for audit log
        
    Returns:
        dict: Result with status and message
    """
    subject = "Reset Your HireToTheMoon Password"
    
    # Format expiration time for display
    expiration_time = (timezone.now() + timezone.timedelta(hours=24)).strftime("%Y-%m-%d %H:%M:%S %Z")
    
    context = {
        'reset_code': reset_code,
        'email': user_email,
        'expiration_time': expiration_time,
        'reset_url': f"https://hiretothemoon.com/reset-password?email={user_email}"
    }
    
    # Generate a reference ID that includes purpose
    reference_id = f"reset_{int(time.time())}_{len(reset_code)}"
    
    email_result = _send_email(
        subject=subject, 
        template_name='password_reset_email',
        context=context,
        to_email=user_email,
        reference_id=reference_id
    )
    
    # Handle and log the email result
    handle_email_response(email_result, user_id, 'PASSWORD_RESET', ip_address, user_agent)
    
    return email_result


def send_account_locked_email(user_email, lock_duration_minutes=30, user_id=None, ip_address=None, user_agent=None):
    """
    Send notification when account is locked due to multiple failed login attempts
    
    Args:
        user_email (str): Recipient email
        lock_duration_minutes (int): Minutes until account is automatically unlocked
        user_id (str/int, optional): User ID for tracking
        ip_address (str, optional): IP address for audit log
        user_agent (str, optional): User agent for audit log
        
    Returns:
        dict: Result with status and message
    """
    subject = "Your HireToTheMoon Account Has Been Temporarily Locked"
    
    locked_time = timezone.now()
    unlock_time = locked_time + timezone.timedelta(minutes=lock_duration_minutes)
    
    context = {
        'email': user_email,
        'locked_time': locked_time.strftime("%Y-%m-%d %H:%M:%S %Z"),
        'unlock_time': unlock_time.strftime("%Y-%m-%d %H:%M:%S %Z"),
        'minutes_remaining': lock_duration_minutes,
        'reset_url': f"https://hiretothemoon.com/reset-password?email={user_email}"
    }
    
    # Generate a reference ID that includes purpose and lock duration
    reference_id = f"locked_{int(time.time())}_{lock_duration_minutes}"
    
    email_result = _send_email(
        subject=subject,
        template_name='account_locked_email',
        context=context,
        to_email=user_email,
        reference_id=reference_id
    )
    
    # Handle and log the email result
    handle_email_response(email_result, user_id, 'ACCOUNT_LOCKED', ip_address, user_agent)
    
    return email_result


def send_password_changed_email(user_email, ip_address=None, user_agent=None, user_id=None):
    """
    Send confirmation when password has been changed
    
    Args:
        user_email (str): Recipient email
        ip_address (str, optional): IP address that initiated the change
        user_agent (str, optional): User agent that initiated the change
        user_id (str/int, optional): User ID for tracking
        
    Returns:
        dict: Result with status and message
    """
    subject = "Your HireToTheMoon Password Has Been Changed"
    
    changed_time = timezone.now().strftime("%Y-%m-%d %H:%M:%S %Z")
    
    context = {
        'email': user_email,
        'changed_time': changed_time,
        'ip_address': ip_address or 'Unknown',
        'user_agent': user_agent or 'Unknown device',
        'report_url': f"https://hiretothemoon.com/report-unauthorized?email={user_email}"
    }
    
    # Generate a reference ID that includes purpose
    reference_id = f"pwd_change_{int(time.time())}"
    
    email_result = _send_email(
        subject=subject,
        template_name='password_changed_email',
        context=context,
        to_email=user_email,
        reference_id=reference_id
    )
    
    # Handle and log the email result
    handle_email_response(email_result, user_id or user_email, 'PASSWORD_CHANGE', ip_address, user_agent)
    
    return email_result


def send_welcome_email(user, ip_address=None, user_agent=None):
    """
    Send welcome email after verification is completed
    
    Args:
        user: User model instance that completed verification
        ip_address (str, optional): IP address for audit log
        user_agent (str, optional): User agent for audit log
        
    Returns:
        dict: Result with status and message
    """
    subject = "Welcome to Hire to the Moon!"
    
    context = {
        'user': user,
        'dashboard_url': 'https://hiretothemoon.com/dashboard',
        'profile_url': 'https://hiretothemoon.com/profile'
    }
    
    # Generate a reference ID that includes purpose
    reference_id = f"welcome_{int(time.time())}"
    
    email_result = _send_email(
        subject=subject,
        template_name='welcome_email',
        context=context,
        to_email=user.email,
        reference_id=reference_id
    )
    
    # Handle and log the email result
    handle_email_response(email_result, user.id, 'WELCOME', ip_address, user_agent)
    
    return email_result


def send_email_change_verification(user, new_email, verification_code, ip_address=None, user_agent=None):
    """
    Send verification code to new email address when user requests an email change
    
    Args:
        user: User model instance requesting email change
        new_email (str): New email address that needs verification
        verification_code (str): Verification code for the new email
        ip_address (str, optional): IP address for audit log
        user_agent (str, optional): User agent for audit log
        
    Returns:
        dict: Result with status and message
    """
    subject = "Verify Your New Email Address"
    
    context = {
        'user': user,
        'verification_code': verification_code,
        'current_email': user.email,
        'new_email': new_email,
        'expiration_hours': 24
    }
    
    # Generate a reference ID that includes purpose
    reference_id = f"email_change_{int(time.time())}_{len(verification_code)}"
    
    # Send to the NEW email address for verification
    email_result = _send_email(
        subject=subject,
        template_name='email_change_verification',
        context=context,
        to_email=new_email,
        reference_id=reference_id
    )
    
    # Handle and log the email result
    handle_email_response(email_result, user.id, 'EMAIL_CHANGE', ip_address, user_agent)
    
    return email_result