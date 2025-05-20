# Credit API Endpoints Documentation

This document describes all REST API endpoints related to credit management in the Hire to the Moon platform.

## Base URL

All API endpoints are relative to the base URL: `/api/v1/credits/`

## Authentication

All endpoints require authentication using JWT tokens. Include the token in the Authorization header:

```
Authorization: Bearer <token>
```

## Endpoints

### 1. Credit Balance

**Endpoint:** `GET /api/v1/credits/balance/`

**Description:**  
Get the current user's credit balance, including subscription and purchased credits.

**Auth Required:** Yes

**Rate Limit:** 60 requests per minute

**Response Format:**
```json
{
  "id": "uuid",
  "subscription_credits_total": 40,
  "subscription_credits_used": 15,
  "subscription_credits_reserved": 5,
  "purchased_credits_total": 20,
  "purchased_credits_used": 10,
  "purchased_credits_reserved": 0,
  "available_subscription_credits": 20,
  "available_purchased_credits": 10,
  "total_available_credits": 30,
  "total_reserved_credits": 5,
  "last_updated": "2025-05-18T14:30:00Z"
}
```

**Notes:**
- This endpoint is cached for 1 minute for improved performance.
- If no credit balance exists, default values of 0 are returned.

### 2. Credit History

**Endpoint:** `GET /api/v1/credits/history/`

**Description:**  
Get a paginated list of the current user's credit transactions.

**Auth Required:** Yes

**Rate Limit:** 30 requests per minute

**Query Parameters:**
- `transaction_type`: Filter by transaction type (allocation, reservation, consumption, refund, expiration, adjustment)
- `credit_source`: Filter by credit source (subscription, purchased, mixed)
- `start_date`: Filter by transactions after this date (YYYY-MM-DD)
- `end_date`: Filter by transactions before this date (YYYY-MM-DD)
- `page`: Page number (default: 1)
- `page_size`: Number of results per page (default: 20, max: 100)

**Response Format:**
```json
{
  "count": 50,
  "next": "http://example.com/api/v1/credits/history/?page=2",
  "previous": null,
  "results": [
    {
      "id": "uuid",
      "transaction_type": "allocation",
      "credit_source": "subscription",
      "amount": 40,
      "description": "Monthly subscription credit allocation",
      "status": "completed",
      "created_at": "2025-05-01T00:00:00Z",
      "updated_at": "2025-05-01T00:00:00Z",
      "reference_id": null,
      "details": null
    },
    // Additional transactions...
  ]
}
```

### 3. Credit Statistics

**Endpoint:** `GET /api/v1/credits/stats/`

**Description:**  
Get aggregated credit usage statistics for the current user.

**Auth Required:** Yes

**Query Parameters:**
- `period_days`: Number of days to analyze (default: 30)

**Response Format:**
```json
{
  "period": {
    "start": "2025-04-18T14:30:00Z",
    "end": "2025-05-18T14:30:00Z"
  },
  "credits_received": {
    "subscription": 40,
    "purchased": 20,
    "total": 60
  },
  "credits_used": {
    "total": 25,
    "by_analysis_type": {
      "resume": 10,
      "job_description": 5,
      "matching": 10
    }
  },
  "current_balance": {
    "subscription_credits": 20,
    "purchased_credits": 10,
    "total_available": 30
  }
}
```

### 4. Credit Packages

**Endpoint:** `GET /api/v1/credits/packages/`

**Description:**  
Get a list of available credit packages for purchase.

**Auth Required:** Yes

**Permission Required:** Premium user

**Response Format:**
```json
[
  {
    "id": "small",
    "name": "Small",
    "credits": 10,
    "price": 9.99
  },
  {
    "id": "medium",
    "name": "Medium",
    "credits": 25,
    "price": 22.99
  },
  {
    "id": "large",
    "name": "Large",
    "credits": 50,
    "price": 39.99
  }
]
```

### 5. Purchase Credits

**Endpoint:** `POST /api/v1/credits/purchase/`

**Description:**  
Initiate purchase of a credit package.

**Auth Required:** Yes

**Permission Required:** Premium user

**Rate Limit:** 10 requests per minute

**Request Body:**
```json
{
  "package_id": "small"
}
```

**Response Format:**
```json
{
  "message": "Credit package purchase initiated",
  "package": {
    "id": "small",
    "name": "Small",
    "credits": 10,
    "product_id": "prod_SKtqMrxqleAu7i",
    "price_id": "price_1RQE34A08iqoQRiBd91Uw7ZZ"
  },
  "checkout_url": "/api/v1/payments/checkout/?package_id=small"
}
```

**Notes:**
- This endpoint validates the package ID and returns a checkout URL for payment.
- Actual payment processing will be implemented in Task #21 (One-time Payments).

### 6. Active Reservations

**Endpoint:** `GET /api/v1/credits/reservations/`

**Description:**  
Get a list of the current user's pending credit reservations.

**Auth Required:** Yes

**Response Format:**
```json
[
  {
    "id": "uuid",
    "analysis_type": "resume",
    "analysis_id": "uuid",
    "subscription_credits": 5,
    "purchased_credits": 0,
    "total_credits": 5,
    "status": "pending",
    "created_at": "2025-05-18T13:30:00Z",
    "updated_at": "2025-05-18T13:30:00Z",
    "expires_at": "2025-05-18T14:00:00Z",
    "completed_at": null,
    "is_expired": false
  }
]
```

## Error Responses

All endpoints may return the following error responses:

### 401 Unauthorized

```json
{
  "detail": "Authentication credentials were not provided."
}
```

### 403 Forbidden

```json
{
  "detail": "You do not have permission to perform this action."
}
```

### 404 Not Found

```json
{
  "detail": "Not found."
}
```

### 429 Too Many Requests

```json
{
  "detail": "Request was throttled. Expected available in X seconds."
}
```

### 400 Bad Request

```json
{
  "field_name": [
    "Error message"
  ]
}
```

## Implementation Notes

1. **Caching**: The balance endpoint is cached for 1 minute to improve performance.
2. **Pagination**: The history endpoint uses pagination to handle large numbers of transactions.
3. **Rate Limiting**: All endpoints have rate limits to prevent abuse.
4. **Permissions**: Some endpoints require premium user permissions.
5. **Filtering**: The history endpoint supports filtering by various parameters.