# Hire to the Moon Backend

A Django-based backend for the Hire to the Moon platform, which provides AI-powered analysis of resumes and job descriptions.

## Project Overview

Hire to the Moon is a platform that uses Gemini LLM to analyze resumes against job descriptions and job descriptions against resumes. The system supports multiple subscription tiers and a credit-based usage model.

### Key Features

- **User Management**: Custom user model with profile types (Candidate, Employer, Premium)
- **Subscription System**: Three subscription tiers with different features and limitations
- **Credit Management**: Credit-based transaction system for analysis operations
- **LLM Integration**: Integration with Gemini LLM for resume and job description analysis
- **Payment Processing**: Stripe integration for subscriptions and credit purchases
- **Security**: JWT authentication, audit logging, and secure API design

## Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/hiretothemoonbackend.git
cd hiretothemoonbackend

# Create and activate a virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your settings

# Apply migrations
python manage.py migrate

# Load subscription plans
python manage.py setup_subscription_plans

# Create a superuser
python manage.py createsuperuser

# Run the development server
python manage.py runserver
```

## Architecture

The backend is built using Django and Django REST Framework, with the following components:

### Apps

- **user_accounts**: User model, profiles, and authentication
- **authentication**: JWT authentication and token management
- **audit**: Audit logging for security and compliance
- **subscriptions**: Subscription plans, credit management, and payments
- **analysis**: Resume and job description analysis with Gemini LLM

### Subscription System

The platform offers three subscription tiers:

1. **Candidate Plan** ($9.99/month):
   - 15 monthly credits
   - Access to candidate-focused analyses only

2. **Employer Plan** ($19.99/month):
   - 25 monthly credits
   - Access to employer-focused analyses only

3. **Premium Plan** ($29.99/month):
   - 40 monthly credits
   - Access to both candidate and employer analyses
   - Ability to purchase additional credits

For more details, see the [Subscription System Documentation](subscriptions/README.md).

### Analysis Types

The platform offers two types of analyses:

1. **Essential Analysis** (1 credit):
   - Basic profile analysis
   - Single API call to Gemini LLM

2. **Deep Analysis** (5 credits):
   - Comprehensive analysis with 9 components
   - Multiple parallel API calls to Gemini LLM
   - Real-time updates via server-sent events

## API Documentation

The API follows RESTful conventions and provides the following endpoints:

### Authentication

- `POST /api/v1/auth/login/` - Log in and get access token
- `POST /api/v1/auth/token/refresh/` - Refresh access token
- `POST /api/v1/auth/logout/` - Logout and invalidate token

### User Management

- `POST /api/v1/accounts/register/` - Register a new user
- `GET /api/v1/profiles/me/` - Get current user's profile
- `PATCH /api/v1/profiles/me/` - Update current user's profile

### Subscription Management

- `GET /api/v1/subscriptions/plans/` - List available subscription plans
- `GET /api/v1/subscriptions/me/` - Get current subscription
- `GET /api/v1/subscriptions/credits/packages/` - List credit packages
- `POST /api/v1/subscriptions/credits/purchase/` - Purchase credits

### Analysis

- `POST /api/v1/analysis/request/` - Submit resume and job description for analysis
- `GET /api/v1/analysis/{uuid}/` - Get analysis result
- `GET /api/v1/analysis/history/` - List analysis history

## Development

### Running Tests

```bash
python manage.py test
```

### Code Style

The project follows PEP 8 guidelines. Use flake8 and black for code linting and formatting:

```bash
flake8 .
black .
```

### Stripe Integration

The platform uses Stripe for payment processing. Key components include:

1. **Environment Setup**:
   - Stripe API keys are stored in environment variables in `.env` file
   - Development/production environment flag controls test/live mode

2. **Customer Management**:
   - Each user gets a Stripe customer ID stored in the database
   - The `StripeCustomerService` handles creating and retrieving customers

3. **Subscription Plans**:
   - Candidate Plan: $9.99/month (15 credits)
   - Employer Plan: $19.99/month (25 credits)
   - Premium Plan: $29.99/month (40 credits)

4. **One-time Credit Packages**:
   - Small Package: 10 credits for $9.99
   - Medium Package: 25 credits for $22.99
   - Large Package: 50 credits for $39.99

5. **Webhook Processing**:
   - Local development uses Stripe CLI for webhook forwarding
   - Production uses verified Stripe webhook signatures

For local development with Stripe:

```bash
# Install Stripe CLI (https://stripe.com/docs/stripe-cli)
stripe login

# Listen for webhook events
stripe listen --forward-to localhost:8000/api/v1/payments/webhook/

# Trigger test events
stripe trigger payment_intent.succeeded
```

## License

This project is licensed under the MIT License - see the LICENSE file for details.