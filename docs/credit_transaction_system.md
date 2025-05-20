# Credit Transaction System Documentation

This document outlines the credit transaction system in the Hire to the Moon platform, which handles credit operations including allocation, reservation, consumption, refunding, and expiration.

## Architecture Overview

The credit transaction system consists of several key components:

1. **Models**: Database tables for storing credit transactions, balances, and reservations
2. **Service Layer**: Business logic for performing credit operations
3. **Signal Handlers**: Logic for maintaining data consistency
4. **Middleware**: For automatically processing expired reservations
5. **Management Commands**: For scheduled tasks (via cron)
6. **Locking Mechanism**: To prevent race conditions during credit operations

## Credit Lifecycle

Credits in the system follow this lifecycle:

1. **Available**: Credits in a user's balance, ready to be used
2. **Reserved**: Credits temporarily allocated for an operation
3. **Consumed**: Credits permanently used for a completed operation
4. **Refunded**: Reserved credits returned to the user's balance
5. **Expired**: Unused subscription credits that reset on renewal

## Credit Types

The system handles two types of credits:

1. **Subscription Credits**: Reset monthly on renewal date
2. **Purchased Credits**: No expiration, used after subscription credits are exhausted

## Key Components

### 1. Models

#### CreditTransaction

An immutable ledger of all credit operations:

- Allocation: Adding credits to a user's account
- Reservation: Reserving credits for an operation
- Consumption: Marking reserved credits as consumed
- Refund: Returning reserved credits to a user's balance
- Expiration: Removing expired credits
- Adjustment: Manual adjustments by an admin

#### CreditBalance

A denormalized model for quick balance lookups:

- Tracks subscription and purchased credits separately
- Provides methods for calculating available credits
- Optimized for performance with efficient database queries

#### CreditReservation

Tracks credits reserved for operations:

- Links to the specific analysis being performed
- Includes expiration time for automatic cleanup
- Tracks status (pending, completed, refunded, expired)

### 2. Service Layer (CreditService)

Core business logic for credit operations:

- `allocate_subscription_credits`: Add subscription credits
- `allocate_purchased_credits`: Add purchased credits
- `reserve_credits`: Reserve credits for an operation
- `consume_reservation`: Mark reserved credits as consumed
- `refund_reservation`: Return reserved credits to balance
- `expire_reservation`: Expire a reservation and refund credits
- `adjust_credits`: Manually adjust a user's credit balance
- `process_expired_reservations`: Process all expired reservations
- `reset_monthly_subscription_credits`: Reset subscription credits on renewal

### 3. Utilities

Helper functions for credit operations:

- `calculate_credit_cost`: Calculate credit cost for an analysis
- `get_credit_usage_stats`: Get usage statistics for a user
- `check_credit_requirements`: Check if a user has enough credits
- `batch_process_expired_reservations`: Process expired reservations in batches

### 4. Middleware

`ExpiredReservationsMiddleware`: Periodically checks and processes expired reservations to maintain system integrity without requiring external scheduled tasks.

### 5. Management Commands

- `process_expired_reservations`: Command to clean up expired reservations
- `reset_monthly_credits`: Command to reset monthly subscription credits

### 6. Locking Mechanism

`with_user_credit_lock`: A decorator that prevents race conditions during credit operations by ensuring only one operation can modify a user's credits at a time.

## Key Workflows

### Credit Reservation Process

1. Check if user has enough credits (`check_credit_requirements`)
2. Calculate required credits from subscription and purchased sources
3. Acquire a lock for the user to prevent race conditions
4. Create a reservation record with expiration time
5. Create a transaction to update the balance
6. Release the lock

### Credit Consumption Process

1. Retrieve the reservation by ID
2. Acquire a lock for the user
3. Update the reservation status to "completed"
4. Create a consumption transaction
5. Update the credit balance via signals
6. Release the lock

### Credit Expiration Process

1. Find all expired reservations (expires_at < current time)
2. For each reservation:
   - Acquire a lock for the user
   - Update the reservation status to "expired"
   - Create a refund transaction
   - Update the credit balance via signals
   - Release the lock

### Monthly Reset Process

1. For each active subscription due for renewal:
   - Acquire a lock for the user
   - Expire any unused subscription credits
   - Reset the subscription credits to the plan's included amount
   - Create an allocation transaction for the new credits
   - Release the lock

## Performance Considerations

1. **Denormalized Balance**: The `CreditBalance` model is denormalized for faster lookups
2. **Batch Processing**: Expired reservations are processed in batches
3. **Background Processing**: Large batches are processed in background threads
4. **Optimistic Locking**: Prevents race conditions during concurrent operations
5. **Transaction Isolation**: All operations are wrapped in database transactions
6. **Indexing**: Strategic indexes on frequently queried fields

## Security Considerations

1. **Immutable Ledger**: All credit changes are recorded in the immutable transaction ledger
2. **Atomic Operations**: Credit operations are atomic (all-or-nothing)
3. **Locking Mechanism**: Prevents race conditions and duplicate operations
4. **Audit Trail**: Complete history of all credit operations
5. **Reservation Timeout**: Automatic cleanup of abandoned reservations

## API Integration

The credit system integrates with the rest of the application through:

1. **Signal Handlers**: Automatically update balances when transactions occur
2. **Service Layer**: Provides a clean API for other parts of the application
3. **Middleware**: Automatically processes expired reservations
4. **Management Commands**: Allow scheduled maintenance operations

## Testing

The credit system includes comprehensive unit tests covering:

1. Credit allocation
2. Credit reservation
3. Credit consumption
4. Credit refunding
5. Credit expiration
6. Monthly reset process
7. Race condition handling

## Scheduled Tasks

For production deployments, configure these cron jobs:

1. **Daily Cleanup**: Run `process_expired_reservations` command daily
2. **Monthly Reset**: Set up a cron job to run on subscription billing dates

## Conclusion

This credit transaction system provides a robust, reliable mechanism for managing credits throughout their lifecycle. The design ensures data integrity, performance, and auditability, while providing clear APIs for integration with the rest of the application.