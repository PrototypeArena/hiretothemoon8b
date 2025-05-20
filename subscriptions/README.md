# Subscription System Documentation

This document provides an overview of the subscription system implementation for the Hire to the Moon platform.

## Subscription Plans

The platform offers three subscription tiers, each with its own features and limitations:

### 1. Candidate Plan ($9.99/month)
- **Monthly Credits**: 15
- **Analysis Access**: Candidate analysis only
- **Credit Usage**:
  - Essential Analysis: 1 credit each (up to 15 analyses per month)
  - Deep Analysis: 5 credits each (up to 3 analyses per month)
  - Or any combination (e.g., 2 deep + 5 essential = 15 credits)
- **Additional Credit Purchase**: Not allowed

### 2. Employer Plan ($19.99/month)
- **Monthly Credits**: 25
- **Analysis Access**: Employer analysis only
- **Credit Usage**:
  - Essential Analysis: 1 credit each (up to 25 analyses per month)
  - Deep Analysis: 5 credits each (up to 5 analyses per month)
  - Or any combination (e.g., 3 deep + 10 essential = 25 credits)
- **Additional Credit Purchase**: Not allowed

### 3. Premium Plan ($29.99/month)
- **Monthly Credits**: 40
- **Analysis Access**: Both candidate and employer analyses
- **Credit Usage**:
  - Essential Analysis: 1 credit each (up to 40 analyses per month)
  - Deep Analysis: 5 credits each (up to 8 analyses per month)
  - Or any combination (e.g., 5 deep + 15 essential = 40 credits)
- **Additional Credit Purchase**: Allowed

## Credit Packages

Premium users can purchase additional credits in the following packages:

1. **Small Package**: 10 credits for $9.99
2. **Medium Package**: 25 credits for $22.99
3. **Large Package**: 50 credits for $39.99

## Credit Usage Rules

1. **Subscription Credits**:
   - Reset on monthly renewal date
   - Used before purchased credits

2. **Purchased Credits**:
   - Do not expire
   - Used after subscription credits are depleted

3. **Credit Reservation**:
   - Credits are reserved at the start of an analysis
   - If the analysis fails, credits are refunded
   - Essential Analysis: 1 credit
   - Deep Analysis: 5 credits

## Stripe Integration

The subscription system integrates with Stripe for payment processing:

1. **Products and Prices**:
   - Each subscription plan has a corresponding Stripe Product and Price
   - Each credit package has a corresponding Stripe Product and Price
   - IDs are stored in settings.py and synced with the database

2. **Customers**:
   - Each user is mapped to a Stripe Customer
   - The Stripe Customer ID is stored in the UserSubscription model

3. **Subscriptions**:
   - Monthly subscriptions are created through Stripe Checkout
   - Subscription status is tracked in both Stripe and our database
   - Events are processed through webhooks

4. **One-time Purchases**:
   - Credit packages are purchased through Stripe Checkout
   - Purchase status is tracked in both Stripe and our database

## Database Models

The subscription system uses the following models:

1. **SubscriptionPlan**:
   - Defines the features and limitations of each plan
   - Maps to Stripe Products and Prices

2. **UserSubscription**:
   - Links users to their current subscription plan
   - Tracks credit usage and renewal periods

3. **SubscriptionHistory**:
   - Records all changes to subscriptions for auditing
   - Tracks credit usage, refunds, and status changes

4. **CreditPackage**:
   - Defines the available credit packages for purchase
   - Maps to Stripe Products and Prices

5. **CreditPurchase**:
   - Records credit package purchases
   - Tracks purchase status and payment details

## Usage

### Setting Up the Subscription System

To set up the subscription system, run the following command:

```bash
python manage.py setup_subscription_plans
```

This will:
1. Load the subscription plans and credit packages from fixtures
2. Verify that the Stripe product and price IDs match the settings

### Using the Subscription Services

The `services.py` module provides functions for common subscription operations:

```python
from subscriptions.services import (
    get_subscription_plan_by_type,
    create_subscription,
    reserve_credits,
    refund_credits
)

# Get a subscription plan
plan = get_subscription_plan_by_type('Premium')

# Create a subscription for a user
subscription = create_subscription(user, plan)

# Reserve credits for an analysis
success = reserve_credits(subscription, 5)  # For deep analysis

# Refund credits if the analysis fails
refund_credits(subscription, 5)
```

### API Endpoints

The following API endpoints are available for subscription management:

- `GET /api/v1/subscriptions/plans/` - List available subscription plans
- `GET /api/v1/subscriptions/me/` - Get current user's subscription
- `GET /api/v1/subscriptions/history/` - List subscription history
- `POST /api/v1/subscriptions/change/` - Change subscription plan
- `POST /api/v1/subscriptions/cancel/` - Cancel subscription
- `POST /api/v1/subscriptions/reactivate/` - Reactivate canceled subscription
- `GET /api/v1/subscriptions/credits/packages/` - List credit packages
- `POST /api/v1/subscriptions/credits/purchase/` - Purchase credits
- `GET /api/v1/subscriptions/credits/history/` - List credit purchase history

#### Subscription Plan Change Endpoint

**Request**:
```json
POST /api/v1/subscriptions/change/
{
    "plan_id": "67b9f4c8-a358-4b36-9f91-95a0d4b4a8c0"
}
```

**Response**:
```json
{
    "message": "Subscription plan changed successfully to Premium Plan.",
    "subscription": {
        "id": "d91e8b64-6f1a-4b3c-9e5d-3f7a8c2b1e0d",
        "plan": {
            "id": "67b9f4c8-a358-4b36-9f91-95a0d4b4a8c0",
            "name": "Premium Plan",
            "plan_type": "Premium",
            "description": "Our most comprehensive plan with access to both candidate and employer analysis perspectives.",
            "price": "29.99",
            "currency": "USD",
            "billing_cycle": "monthly",
            "monthly_credits": 40,
            "can_access_candidate_analysis": true,
            "can_access_employer_analysis": true,
            "can_purchase_additional_credits": true
        },
        "status": "Active",
        "current_period_credits": 40,
        "current_period_credits_used": 0,
        "purchased_credits": 0,
        "purchased_credits_used": 0,
        "available_subscription_credits": 40,
        "available_purchased_credits": 0,
        "total_available_credits": 40,
        "is_active": true,
        "start_date": "2025-05-19T12:00:00Z",
        "current_period_start": "2025-05-19T12:00:00Z",
        "current_period_end": "2025-06-18T12:00:00Z",
        "canceled_at": null
    }
}
```

#### Subscription Cancellation Endpoint

**Request**:
```json
POST /api/v1/subscriptions/cancel/
```

**Response**:
```json
{
    "message": "Subscription canceled successfully.",
    "subscription": {
        "id": "d91e8b64-6f1a-4b3c-9e5d-3f7a8c2b1e0d",
        "plan": {
            "id": "67b9f4c8-a358-4b36-9f91-95a0d4b4a8c0",
            "name": "Premium Plan",
            "plan_type": "Premium",
            "description": "Our most comprehensive plan with access to both candidate and employer analysis perspectives.",
            "price": "29.99",
            "currency": "USD",
            "billing_cycle": "monthly",
            "monthly_credits": 40,
            "can_access_candidate_analysis": true,
            "can_access_employer_analysis": true,
            "can_purchase_additional_credits": true
        },
        "status": "Canceled",
        "current_period_credits": 40,
        "current_period_credits_used": 0,
        "purchased_credits": 0,
        "purchased_credits_used": 0,
        "available_subscription_credits": 40,
        "available_purchased_credits": 0,
        "total_available_credits": 40,
        "is_active": false,
        "start_date": "2025-05-19T12:00:00Z",
        "current_period_start": "2025-05-19T12:00:00Z",
        "current_period_end": "2025-06-18T12:00:00Z",
        "canceled_at": "2025-05-19T14:30:00Z"
    }
}
```

#### Subscription Reactivation Endpoint

**Request**:
```json
POST /api/v1/subscriptions/reactivate/
```

**Response**:
```json
{
    "message": "Subscription reactivated successfully.",
    "subscription": {
        "id": "d91e8b64-6f1a-4b3c-9e5d-3f7a8c2b1e0d",
        "plan": {
            "id": "67b9f4c8-a358-4b36-9f91-95a0d4b4a8c0",
            "name": "Premium Plan",
            "plan_type": "Premium",
            "description": "Our most comprehensive plan with access to both candidate and employer analysis perspectives.",
            "price": "29.99",
            "currency": "USD",
            "billing_cycle": "monthly",
            "monthly_credits": 40,
            "can_access_candidate_analysis": true,
            "can_access_employer_analysis": true,
            "can_purchase_additional_credits": true
        },
        "status": "Active",
        "current_period_credits": 40,
        "current_period_credits_used": 0,
        "purchased_credits": 0,
        "purchased_credits_used": 0,
        "available_subscription_credits": 40,
        "available_purchased_credits": 0,
        "total_available_credits": 40,
        "is_active": true,
        "start_date": "2025-05-19T12:00:00Z",
        "current_period_start": "2025-05-19T15:00:00Z",
        "current_period_end": "2025-06-18T15:00:00Z",
        "canceled_at": null
    }
}

## Initialization Process

When a user signs up, they need to select a subscription plan. The subscription process is as follows:

1. User selects a plan from the available options
2. System creates a Stripe Checkout session for the selected plan
3. User completes the checkout process on Stripe
4. Stripe webhook notifies our system of the successful payment
5. System creates a UserSubscription for the user
6. User is redirected to the application with their active subscription