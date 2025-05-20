from django.utils import timezone
from django.db import transaction

from .models import CreditReservation, CreditTransaction, CreditBalance


def calculate_credit_cost(analysis_type, document_length=None, options=None):
    """
    Calculate the credit cost for a specific analysis type.
    
    Args:
        analysis_type: Type of analysis (resume, job_description, matching)
        document_length: Optional length of document (for variable pricing)
        options: Optional dictionary of analysis options that might affect pricing
    
    Returns:
        int: Number of credits required
    """
    # Basic pricing model
    base_costs = {
        'resume': 5,
        'job_description': 5,
        'matching': 10,
        'deep_matching': 15,
    }
    
    # Get base cost
    base_cost = base_costs.get(analysis_type, 10)  # Default to 10 if unknown type
    
    # Apply modifiers based on document length
    if document_length:
        # Example: Add 1 credit per 1000 characters over 5000
        if document_length > 5000:
            length_modifier = (document_length - 5000) // 1000
            base_cost += length_modifier
    
    # Apply modifiers based on options
    if options:
        # Example: Additional cost for premium features
        if options.get('premium_insights', False):
            base_cost += 5
        
        # Example: Additional cost for rush processing
        if options.get('rush', False):
            base_cost += 3
    
    return max(1, base_cost)  # Ensure at least 1 credit


def get_credit_usage_stats(user, period_start=None, period_end=None):
    """
    Get credit usage statistics for a user.
    
    Args:
        user: The user to get stats for
        period_start: Optional start date for the period
        period_end: Optional end date for the period
    
    Returns:
        dict: Dictionary of credit usage statistics
    """
    # Set default period if not provided
    if period_end is None:
        period_end = timezone.now()
    if period_start is None:
        # Default to 30 days
        period_start = period_end - timezone.timedelta(days=30)
    
    # Get transactions in the period
    transactions = CreditTransaction.objects.filter(
        user=user,
        created_at__gte=period_start,
        created_at__lte=period_end
    )
    
    # Calculate statistics
    allocations = transactions.filter(transaction_type='allocation')
    subscription_allocations = allocations.filter(source='subscription')
    purchase_allocations = allocations.filter(source='purchase')
    
    consumption = transactions.filter(transaction_type__in=['reservation', 'consumption'])
    
    # Group by analysis type
    analysis_breakdown = {}
    for reservation in CreditReservation.objects.filter(
        user=user,
        created_at__gte=period_start,
        created_at__lte=period_end,
        status__in=['completed', 'pending']
    ):
        analysis_type = reservation.analysis_type
        if analysis_type not in analysis_breakdown:
            analysis_breakdown[analysis_type] = 0
        analysis_breakdown[analysis_type] += reservation.amount
    
    # Get current balance
    try:
        balance = CreditBalance.objects.get(user=user)
        current_balance = {
            'subscription_credits': balance.subscription_credits_total - balance.subscription_credits_used,
            'purchased_credits': balance.purchased_credits_total - balance.purchased_credits_used,
            'total_available': balance.available_credits
        }
    except CreditBalance.DoesNotExist:
        current_balance = {
            'subscription_credits': 0,
            'purchased_credits': 0,
            'total_available': 0
        }
    
    return {
        'period': {
            'start': period_start,
            'end': period_end
        },
        'credits_received': {
            'subscription': sum(t.amount for t in subscription_allocations if t.amount > 0),
            'purchased': sum(t.amount for t in purchase_allocations if t.amount > 0),
            'total': sum(t.amount for t in allocations if t.amount > 0)
        },
        'credits_used': {
            'total': abs(sum(t.amount for t in consumption if t.amount < 0)),
            'by_analysis_type': analysis_breakdown
        },
        'current_balance': current_balance
    }


@transaction.atomic
def check_credit_requirements(user, analysis_type, document_length=None, options=None):
    """
    Check if a user has enough credits for an analysis and calculate the cost.
    
    Args:
        user: The user to check credits for
        analysis_type: Type of analysis
        document_length: Optional document length
        options: Optional analysis options
    
    Returns:
        tuple: (has_enough, required_credits, available_credits, credit_breakdown)
    """
    # Calculate required credits
    required_credits = calculate_credit_cost(analysis_type, document_length, options)
    
    # Get available credits
    try:
        balance = CreditBalance.objects.get(user=user)
        available_subscription_credits = balance.available_subscription_credits
        available_purchased_credits = balance.available_purchased_credits
        available_credits = available_subscription_credits + available_purchased_credits
    except CreditBalance.DoesNotExist:
        available_subscription_credits = 0
        available_purchased_credits = 0
        available_credits = 0
    
    # Check if user has enough credits
    has_enough = available_credits >= required_credits
    
    # Calculate how many of each type would be used
    # Prioritize subscription credits before purchased credits
    subscription_credits_to_use = min(required_credits, available_subscription_credits)
    purchased_credits_to_use = min(required_credits - subscription_credits_to_use, available_purchased_credits)
    
    credit_breakdown = {
        'subscription_credits': subscription_credits_to_use,
        'purchased_credits': purchased_credits_to_use,
        'total': subscription_credits_to_use + purchased_credits_to_use
    }
    
    return (has_enough, required_credits, available_credits, credit_breakdown)


def batch_process_expired_reservations(batch_size=50):
    """
    Process expired reservations in batches for better performance.
    
    Args:
        batch_size: Maximum number of reservations to process at once
        
    Returns:
        int: Number of processed reservations
    """
    from .services import CreditService
    
    now = timezone.now()
    expired_reservations = CreditReservation.objects.filter(
        status='pending',
        expires_at__lt=now
    ).select_related('user').order_by('expires_at')[:batch_size]
    
    processed_count = 0
    
    for reservation in expired_reservations:
        try:
            with transaction.atomic():
                CreditService.expire_reservation(reservation.id)
                processed_count += 1
        except Exception as e:
            # Log the error but continue processing other reservations
            import logging
            logger = logging.getLogger(__name__)
            logger.error(f"Error processing expired reservation {reservation.id}: {str(e)}", exc_info=True)
    
    return processed_count