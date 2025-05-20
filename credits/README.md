# Credits App

This Django app manages the credit system for the Hire to the Moon platform. Credits are the platform's currency for performing AI-powered analyses of resumes, job descriptions, and candidate-job matching.

## Features

- **Credit Transactions**: Immutable ledger of all credit operations
- **Credit Balance**: Denormalized model for efficient balance lookups
- **Credit Reservations**: System for reserving credits during analysis operations
- **Service Layer**: Business logic for credit operations
- **Automated Expiration**: System to automatically expire and refund unused credit reservations
- **Monthly Resets**: Process to reset subscription credits monthly

## Credit Types

The system supports two types of credits:

1. **Subscription Credits**: Reset monthly based on the user's subscription plan
2. **Purchased Credits**: Permanent credits bought separately from subscription

## Credit States

Credits can exist in several states:

- **Available**: Credits available for use
- **Reserved**: Credits temporarily reserved for an operation
- **Consumed**: Credits permanently consumed by a completed operation
- **Refunded**: Previously reserved credits returned to the balance
- **Expired**: Unused subscription credits from previous periods

## Usage

### Allocating Credits

```python
from credits.services import CreditService

# Allocate subscription credits (e.g., monthly reset)
CreditService.allocate_subscription_credits(
    user=user,
    amount=100,
    subscription=subscription
)

# Allocate purchased credits (e.g., credit package purchase)
CreditService.allocate_purchased_credits(
    user=user,
    amount=50,
    purchase=purchase
)
```

### Reserving and Using Credits

```python
# Reserve credits for an operation
reservation = CreditService.reserve_credits(
    user=user,
    amount=10,
    analysis_type='resume'
)

# After successful operation, mark as consumed
CreditService.consume_reservation(
    reservation_id=reservation.id,
    analysis_id='analysis-123'
)

# If operation failed or was cancelled, refund the credits
CreditService.refund_reservation(
    reservation_id=reservation.id,
    reason='Analysis cancelled by user'
)
```

### Managing Expired Reservations

The system includes methods to handle expired reservations:

- A middleware periodically checks for expired reservations
- A management command can be run via cron or other scheduler

```bash
# Process all expired reservations
python manage.py process_expired_reservations
```

### Monthly Credit Reset

Subscription credits reset monthly:

```bash
# Reset all subscription credits (typically run via cron)
python manage.py reset_monthly_credits
```

## Configuration

Credit system settings can be configured in the project's settings:

```python
# Credit system settings
CREDIT_SETTINGS = {
    'RESERVATION_EXPIRY_MINUTES': 30,  # How long credits stay reserved before auto-expiry
    'MONTHLY_RESET_ENABLED': True,     # Whether to reset subscription credits monthly
    'EXPIRED_RESERVATION_CHECK_INTERVAL': 300,  # How often to check for expired reservations (in seconds)
}

# Credit costs for different operations
CREDIT_COSTS = {
    'resume_analysis': 5,
    'job_description_analysis': 5,
    'matching_analysis': 10,
    'deep_matching': 15,
}
```