# Stripe Webhook Setup Guide

This document explains how to set up and test Stripe webhooks for the payment processing system.

## Overview

Stripe webhooks are used to notify our application about events that happen in Stripe, such as:

- Completed checkout sessions (for new subscriptions and one-time payments)
- Invoice payments (for subscription renewals)
- Failed payments
- Subscription updates
- Subscription cancellations

## Configuration

### Production Setup

1. **Create Webhook Endpoint in Stripe Dashboard**:
   - Go to the [Stripe Dashboard](https://dashboard.stripe.com/webhooks)
   - Click "Add endpoint"
   - Enter your webhook URL: `https://your-domain.com/api/v1/subscriptions/webhook/`
   - Select events to listen for:
     - `checkout.session.completed`
     - `invoice.paid`
     - `invoice.payment_failed`
     - `customer.subscription.updated`
     - `customer.subscription.deleted`

2. **Get the Webhook Secret**:
   - After creating the webhook, Stripe will generate a signing secret
   - Add this secret to your environment variables or .env file:
     ```
     STRIPE_WEBHOOK_SECRET=whsec_your_webhook_secret
     ```

3. **Configure Your Application**:
   - Ensure your application loads the webhook secret from environment variables
   - Verify the webhook endpoint is properly registered in your URL configuration

### Local Development Setup

For local development, you can use the Stripe CLI to forward webhook events to your local server.

1. **Install Stripe CLI**:
   - Follow the [installation instructions](https://stripe.com/docs/stripe-cli#install) for your platform

2. **Login to Stripe CLI**:
   ```bash
   stripe login
   ```

3. **Start Webhook Forwarding**:
   ```bash
   stripe listen --forward-to localhost:8000/api/v1/subscriptions/webhook/
   ```
   - This command will output a webhook signing secret - save this to your .env file

4. **Trigger Test Events**:
   ```bash
   stripe trigger checkout.session.completed
   stripe trigger invoice.paid
   stripe trigger invoice.payment_failed
   stripe trigger customer.subscription.updated
   stripe trigger customer.subscription.deleted
   ```

### Development Without Stripe CLI

Our application also provides utilities for testing webhooks without Stripe CLI:

```python
from subscriptions.webhooks import simulate_event

# Simulate a checkout.session.completed event for a subscription
event = simulate_event('checkout.session.completed', user=user)

# Process the event manually
from subscriptions.webhooks import handle_checkout_session_completed
result = handle_checkout_session_completed(event)
```

## Webhook Handlers

The following webhook handlers are available:

1. **`handle_checkout_session_completed`**:
   - Handles completed checkout sessions
   - Creates subscriptions or processes one-time payments

2. **`handle_invoice_paid`**:
   - Handles successful invoice payments
   - Resets subscription credits on renewal

3. **`handle_invoice_payment_failed`**:
   - Handles failed invoice payments
   - Updates subscription status to "Past Due"

4. **`handle_customer_subscription_updated`**:
   - Handles subscription updates
   - Updates subscription status and plan

5. **`handle_customer_subscription_deleted`**:
   - Handles subscription deletions
   - Cancels the subscription in our system

## Event Processing

Events are processed idempotently to prevent duplicate processing. If an event with the same ID is received multiple times, only the first occurrence will be processed.

## Testing

The webhook system has comprehensive tests to ensure it works correctly. You can run the tests with:

```bash
python manage.py test subscriptions.tests.test_webhooks
```

## Troubleshooting

Common issues and their solutions:

### Webhook Verification Failures

If you see signature verification errors:
- Make sure you're using the correct webhook secret
- Check that your webhook URL is correctly configured
- Verify that the request is not being modified by middleware

### Missing Event Handlers

If certain events are not being processed:
- Check if the event type is supported in the `get_event_handler` function
- Ensure the handler function is correctly implemented

### Database Transaction Issues

If database changes are not being saved:
- Ensure that transaction management is properly configured
- Check for exceptions that might be causing transaction rollback