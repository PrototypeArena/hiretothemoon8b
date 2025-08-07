

from pathlib import Path
import os
from datetime import timedelta
from dotenv import load_dotenv

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# Load environment variables from .env file
load_dotenv(os.path.join(BASE_DIR, '.env'))
# Debug environment variables loading
print("==== DATABASE ENVIRONMENT VARIABLES ====")
print(f"HOST: {os.environ.get('POSTGRES_HOST', 'NOT FOUND')}")
print(f"PORT: {os.environ.get('POSTGRES_PORT', 'NOT FOUND')}")
print(f"DB: {os.environ.get('POSTGRES_DB', 'NOT FOUND')}")
print(f"USER: {os.environ.get('POSTGRES_USER', 'NOT FOUND')}")
print(f"PASSWORD: {'*****' if os.environ.get('POSTGRES_PASSWORD') else 'NOT FOUND'}")
print("=======================================")

# Quick-start development settings - unsuitable for production
# See https://docs.djangoproject.com/en/5.2/howto/deployment/checklist/

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-u8syl^0k(#u@m&p-1wt9b@-q#7nuiza(vewbnj%up8w899(++='

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

# Update these settings based on your deployment environment
ALLOWED_HOSTS = ['api.hiretothemoon.com', 'auth.hiretothemoon.com', 'localhost', '127.0.0.1']


# Application definition

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    # Third-party apps
    'rest_framework',  # Django REST Framework for building APIs
    'rest_framework_simplejwt',  # JWT authentication
    'drf_yasg',  # Swagger API documentation
    'corsheaders',  # Handle CORS (Cross-Origin Resource Sharing)
    'django_celery_beat',  # Celery beat scheduler using database
    'django_celery_results',  # Store Celery task results in database

    # Custom apps
    'user_accounts',  # Handles user registration, profiles, etc.
    'authentication',  # Authentication related functionality
    'audit',  # Audit logging functionality
    'subscriptions',  # Subscription management
    'credits',  # Credit management and transactions
    'analysis',  # Analysis functionality for resumes and job descriptions
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'corsheaders.middleware.CorsMiddleware',  # CORS middleware - must be before CommonMiddleware
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
    'credits.middleware.ExpiredReservationsMiddleware',  # Process expired credit reservations
]

# CORS settings - define which domains can access your API
CORS_ALLOWED_ORIGINS = [
    "https://hiretothemoon.com",
    "https://www.hiretothemoon.com",
    "http://localhost:4200",  # For local development frontend
]

ROOT_URLCONF = 'hire_to_the_moon.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'hire_to_the_moon.wsgi.application'


# Database configuration for PostgreSQL - Using environment variables
# https://docs.djangoproject.com/en/5.2/ref/settings/#databases

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': os.environ.get('POSTGRES_DB', 'postgres'),
        'USER': os.environ.get('POSTGRES_USER', 'postgres'),
        'PASSWORD': os.environ.get('POSTGRES_PASSWORD', ''),
        'HOST': os.environ.get('POSTGRES_HOST', 'localhost'),
        'PORT': os.environ.get('POSTGRES_PORT', '5432'),
    }
}

# Tell Django to use our custom User model instead of the default one
AUTH_USER_MODEL = 'user_accounts.User'

# REST Framework settings
REST_FRAMEWORK = {
    'DEFAULT_AUTHENTICATION_CLASSES': (
        'rest_framework_simplejwt.authentication.JWTAuthentication', # Use JWT for authentication
    ),
    'DEFAULT_PERMISSION_CLASSES': (
        'rest_framework.permissions.IsAuthenticated', # Require authentication by default
    ),
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 10,
    'DEFAULT_THROTTLE_CLASSES': [
        'rest_framework.throttling.AnonRateThrottle',
        'rest_framework.throttling.UserRateThrottle',
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '20/hour',           # Default rate for anonymous users
        'user': '100/hour',          # Default rate for authenticated users
        'auth': '5/minute',          # Rate for authentication endpoints
        'password_reset': '5/hour',  # Rate for password reset endpoints
        'register': '5/hour',        # Rate for registration
        'email_verify': '10/hour',   # Rate for email verification endpoints
        'email_change': '3/hour',    # Rate for email change endpoints
        'profile': '200/hour',       # Rate for profile operations (increased for dashboard usage)
    }
}

# JWT settings
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(minutes=15),  # Short-lived access tokens
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),     # Long-lived refresh tokens
    'ROTATE_REFRESH_TOKENS': True,                  # Generate new refresh token when refreshing
    'BLACKLIST_AFTER_ROTATION': True,               # Blacklist old refresh tokens
    'ALGORITHM': 'HS256',                           # Token encryption algorithm
    'SIGNING_KEY': SECRET_KEY,                      # Use Django's secret key for signing
    'AUTH_HEADER_TYPES': ('Bearer',),               # Auth header format: "Bearer <token>"
    'USER_ID_FIELD': 'id',                          # Field in User model that's the unique identifier
    'USER_ID_CLAIM': 'user_id',                     # Claim in JWT that contains user ID
}


# Password validation
# https://docs.djangoproject.com/en/5.2/ref/settings/#auth-password-validators

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
        'OPTIONS': {
            'min_length': 8,  # Require at least 8 characters
        }
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


# Internationalization
# https://docs.djangoproject.com/en/5.2/topics/i18n/

LANGUAGE_CODE = 'en-us'

TIME_ZONE = 'UTC'

USE_I18N = True

USE_TZ = True


# Static files (CSS, JavaScript, Images)
# https://docs.djangoproject.com/en/5.2/howto/static-files/

STATIC_URL = 'static/'
STATIC_ROOT = os.path.join(BASE_DIR, 'staticfiles')

# Default primary key field type
# https://docs.djangoproject.com/en/5.2/ref/settings/#default-auto-field

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Email Configuration with AWS SES
# Using django-ses backend (recommended)
EMAIL_BACKEND = 'django_ses.SESBackend'
AWS_ACCESS_KEY_ID = os.environ.get('AWS_ACCESS_KEY_ID', 'placeholder_access_key_id')
AWS_SECRET_ACCESS_KEY = os.environ.get('AWS_SECRET_ACCESS_KEY', 'placeholder_secret_access_key')
AWS_SES_REGION_NAME = 'us-east-1'

# Common email settings
DEFAULT_FROM_EMAIL = 'verify@hiretothemoon.com'
SERVER_EMAIL = 'verify@hiretothemoon.com'

# Stripe Settings
STRIPE_PUBLISHABLE_KEY = os.environ.get('STRIPE_PUBLISHABLE_KEY', 'pk_test_placeholder_key')
STRIPE_SECRET_KEY = os.environ.get('STRIPE_SECRET_KEY', 'sk_test_placeholder_key')
STRIPE_WEBHOOK_SECRET = os.environ.get('STRIPE_WEBHOOK_SECRET', '')
STRIPE_ENVIRONMENT = os.environ.get('STRIPE_ENVIRONMENT', 'development')  # 'development' or 'production'

# Anthropic Claude API Settings
ANTHROPIC_API_KEY = os.environ.get('ANTHROPIC_API_KEY', '')

# Google Gemini API Settings
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY', 'AIzaSyBndrC9CbuZuMSa2EDuhxg0jAdZUnkzL_E')

# Stripe Product and Price IDs
STRIPE_PRODUCTS = {
    'subscription_plans': {
        'candidate': {
            'product_id': 'prod_SKtgzK2iQbZEg9',
            'price_id': 'price_1RQDspA08iqoQRiBmdNZzDgE',
            'monthly_credits': 15
        },
        'employer': {
            'product_id': 'prod_SKtmE0i3asSrXT',
            'price_id': 'price_1RQDyrA08iqoQRiBs31DRMLU',
            'monthly_credits': 25
        },
        'premium': {
            'product_id': 'prod_SKto3Si1NPERJF',
            'price_id': 'price_1RQE0eA08iqoQRiB6uP7o9Q4',
            'monthly_credits': 40
        }
    },
    'credit_packages': {
        'small': {
            'product_id': 'prod_SKtqMrxqleAu7i',
            'price_id': 'price_1RQE34A08iqoQRiBd91Uw7ZZ',
            'credits': 10
        },
        'medium': {
            'product_id': 'prod_SKttItxjehaRRA',
            'price_id': 'price_1RQE5cA08iqoQRiBnstjXelC',
            'credits': 25
        },
        'large': {
            'product_id': 'prod_SKtwYbF15wf7UY',
            'price_id': 'price_1RQE8DA08iqoQRiBoB8h4toE',
            'credits': 50
        }
    }
}

# For debugging, you can uncomment this to see emails in console instead of sending them
# EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'

# Logging configuration
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {message}',
            'style': '{',
        },
        'simple': {
            'format': '{levelname} {message}',
            'style': '{',
        },
        'json': {
            'format': '{"time": "%(asctime)s", "level": "%(levelname)s", "message": "%(message)s", "module": "%(module)s"}',
            'style': '%',
        },
        'celery_verbose': {
            'format': '{levelname} {asctime} {module} {message} {task_id} {task_name} {retry_count}',
            'style': '{',
        },
    },
    'handlers': {
        'console': {
            'level': 'DEBUG',
            'class': 'hire_to_the_moon.logging_handlers.WindowsUnicodeStreamHandler',
            'formatter': 'verbose',
            'stream': 'ext://sys.stdout',
        },
        'file': {
            'level': 'INFO',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': os.path.join(BASE_DIR, 'logs/django.log'),
            'maxBytes': 1024 * 1024 * 5,  # 5 MB
            'backupCount': 5,
            'formatter': 'verbose',
        },
        'email_file': {
            'level': 'INFO',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': os.path.join(BASE_DIR, 'logs/email.log'),
            'maxBytes': 1024 * 1024 * 5,  # 5 MB
            'backupCount': 5,
            'formatter': 'json',
        },
        'security_file': {
            'level': 'INFO',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': os.path.join(BASE_DIR, 'logs/security.log'),
            'maxBytes': 1024 * 1024 * 5,  # 5 MB
            'backupCount': 5,
            'formatter': 'json',
        },
        'celery_file': {
            'level': 'INFO',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': os.path.join(BASE_DIR, 'logs/celery.log'),
            'maxBytes': 1024 * 1024 * 5,  # 5 MB
            'backupCount': 5,
            'formatter': 'celery_verbose',
        },
        'analysis_file': {
            'level': 'INFO',
            'class': 'logging.handlers.RotatingFileHandler',
            'filename': os.path.join(BASE_DIR, 'logs/analysis.log'),
            'maxBytes': 1024 * 1024 * 5,  # 5 MB
            'backupCount': 5,
            'formatter': 'verbose',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['console', 'file'],
            'level': 'INFO',
            'propagate': True,
        },
        'email.sending': {
            'handlers': ['console', 'email_file'],
            'level': 'INFO',
            'propagate': False,
        },
        'security': {
            'handlers': ['console', 'security_file'],
            'level': 'INFO',
            'propagate': False,
        },
        'celery': {
            'handlers': ['console', 'celery_file'],
            'level': 'INFO',
            'propagate': False,
        },
        'celery.task': {
            'handlers': ['console', 'celery_file'],
            'level': 'INFO',
            'propagate': False,
        },
        'celery.worker': {
            'handlers': ['console', 'celery_file'],
            'level': 'INFO',
            'propagate': False,
        },
        'analysis': {
            'handlers': ['console', 'analysis_file'],
            'level': 'INFO',
            'propagate': False,
        },
        'analysis.tasks': {
            'handlers': ['console', 'analysis_file', 'celery_file'],
            'level': 'INFO',
            'propagate': False,
        },
    },
}

# Ensure logs directory exists
os.makedirs(os.path.join(BASE_DIR, 'logs'), exist_ok=True)

# Celery Configuration - Using PostgreSQL instead of Redis
# Use SQLAlchemy with PostgreSQL as message broker
db_host = os.environ.get('POSTGRES_HOST', 'localhost')
db_port = os.environ.get('POSTGRES_PORT', '5432')
db_name = os.environ.get('POSTGRES_DB', 'postgres')
db_user = os.environ.get('POSTGRES_USER', 'postgres')
db_password = os.environ.get('POSTGRES_PASSWORD', '')

# URL encode the password to handle special characters
from urllib.parse import quote_plus
db_password_encoded = quote_plus(db_password)

# Use SQLAlchemy transport for Celery with PostgreSQL
CELERY_BROKER_URL = f'sqlalchemy+postgresql://{db_user}:{db_password_encoded}@{db_host}:{db_port}/{db_name}'
# Use django-celery-results for storing results
CELERY_RESULT_BACKEND = 'django-db'
# Cache results for 1 hour
CELERY_CACHE_BACKEND = 'django-cache'
CELERY_RESULT_EXPIRES = 3600
CELERY_ACCEPT_CONTENT = ['json']
CELERY_TASK_SERIALIZER = 'json'
CELERY_RESULT_SERIALIZER = 'json'
CELERY_TIMEZONE = TIME_ZONE
# SQLAlchemy transport settings - Optimized for immediate processing
CELERY_BROKER_TRANSPORT_OPTIONS = {
    'pool_size': 10,
    'pool_recycle': 3600,
    'pool_pre_ping': True,
}
CELERY_BROKER_CONNECTION_RETRY_ON_STARTUP = True
CELERY_TASK_ACKS_LATE = True
# Optimized for immediate processing
CELERY_WORKER_PREFETCH_MULTIPLIER = 1  # Process one task at a time
CELERY_WORKER_MAX_TASKS_PER_CHILD = 1000  # Restart worker after 1000 tasks
CELERY_WORKER_DISABLE_RATE_LIMITS = True  # Disable rate limiting for faster processing
# Task execution settings
CELERY_TASK_TIME_LIMIT = 60 * 30  # 30 minutes
CELERY_TASK_SOFT_TIME_LIMIT = 60 * 25  # 25 minutes
CELERY_TASK_DEFAULT_RETRY_DELAY = 5  # 5 seconds
CELERY_TASK_MAX_RETRIES = 3
# Immediate task processing
CELERY_TASK_ALWAYS_EAGER = False  # Don't execute synchronously
CELERY_TASK_EAGER_PROPAGATES = False

# Faster task pickup settings for SQLAlchemy transport
CELERY_WORKER_SEND_TASK_EVENTS = True
CELERY_TASK_SEND_SENT_EVENT = True

# Reduce polling intervals by using worker optimization settings
CELERYD_PREFETCH_MULTIPLIER = 1
CELERYD_MAX_TASKS_PER_CHILD = 1000

# Worker heartbeat settings for faster responsiveness
CELERY_WORKER_HEARTBEAT_INTERVAL = 10  # Send heartbeat every 10 seconds
CELERY_WORKER_TASK_TIME_LIMIT = 30 * 60  # 30 minutes
CELERY_WORKER_TASK_SOFT_TIME_LIMIT = 25 * 60  # 25 minutes

# Celery Queues
CELERY_TASK_DEFAULT_QUEUE = 'default'
CELERY_TASK_QUEUES = {
    'default': {
        'exchange': 'default',
        'routing_key': 'default',
    },
    'analysis': {
        'exchange': 'analysis',
        'routing_key': 'analysis',
    },
    'essential_analysis': {
        'exchange': 'essential_analysis',
        'routing_key': 'essential_analysis',
    },
    'email': {
        'exchange': 'email',
        'routing_key': 'email',
    },
    'maintenance': {
        'exchange': 'maintenance',
        'routing_key': 'maintenance',
    },
}

# Celery Route task to queues
CELERY_TASK_ROUTES = {
    # Analysis tasks
    'analysis.tasks.*': {'queue': 'analysis'},
    'analysis.tasks.essential_analysis.*': {'queue': 'essential_analysis'},
    
    # Email tasks
    'user_accounts.tasks.send_*': {'queue': 'email'},
    
    # Maintenance tasks
    'credits.tasks.*': {'queue': 'maintenance'},
    'subscriptions.tasks.*': {'queue': 'maintenance'},
}

# Celery Beat Schedule
CELERY_BEAT_SCHEDULE = {
    'process-expired-reservations': {
        'task': 'credits.tasks.process_expired_reservations',
        'schedule': 60.0 * 10,  # Run every 10 minutes
        'options': {'queue': 'maintenance'},
    },
    'reset-monthly-credits': {
        'task': 'credits.tasks.reset_monthly_credits',
        'schedule': 60.0 * 60 * 24,  # Run daily
        'options': {'queue': 'maintenance'},
    },
}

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
}

# Analysis settings
ANALYSIS_SETTINGS = {
    'ESSENTIAL_ANALYSIS_COST': 1,  # Credit cost for Essential analysis
    'MAX_RESUME_SIZE_MB': 30,      # Maximum resume file size in MB
    'MAX_RESUME_PAGES': 5,         # Maximum number of pages in a resume
    'MIN_JD_LENGTH': 1000,         # Minimum length for job descriptions (characters)
    'MAX_JD_LENGTH': 100000,        # Maximum length for job descriptions (characters)
    'PROMPT_TEMPLATES_DIR': {
        'candidate': {
            'essential': os.path.join(BASE_DIR, 'analysis', 'prompt_engineering', 'candidate_essential_analysis_prompts'),
        },
        'employer': {
            'essential': os.path.join(BASE_DIR, 'analysis', 'prompt_engineering', 'employer_essential_analysis_prompts'),
        }
    },
    'SUPPORTED_RESUME_FORMATS': ['application/pdf', 'application/msword', 'application/vnd.openxmlformats-officedocument.wordprocessingml.document'],
    'ANALYSIS_TIMEOUT_SECONDS': 300,  # 5 minutes for async compatibility
    'TASK_MAX_RETRIES': 3,            # Maximum number of retries for analysis tasks
    'TASK_RETRY_DELAY': 5,            # Delay between retries in seconds
}

# Async Analysis Settings - CRITICAL FOR PREVENTING HANGING
ASYNC_ANALYSIS_SETTINGS = {
    'TOTAL_TIMEOUT': 300,           # 5 minutes total (down from 2000 seconds)
    'REQUEST_TIMEOUT': 60,          # 1 minute per request  
    'INTER_CHUNK_TIMEOUT': 5,       # 5 seconds between chunks (SOLVES HANGING)
    'CONNECTION_TIMEOUT': 10,       # 10 seconds connection
    'MAX_RETRIES': 3,               # Tenacity retry attempts
    'RETRY_WAIT_MIN': 1,            # Minimum wait between retries
    'RETRY_WAIT_MAX': 10,           # Maximum wait between retries
    'HTTP_POOL_CONNECTIONS': 20,    # HTTPX connection pool
    'HTTP_POOL_MAXSIZE': 10,        # HTTPX max connections per pool
}

# Deep Analysis Thread Pool Settings - CRITICAL FIX FOR TIMEOUT ISSUE
# Each of 10 parallel tasks needs ~3 database operations (save, refresh, error handling)
# Default Django thread pool only has ~10 threads, causing thread starvation
DEEP_ANALYSIS_DB_THREADS = 30  # Sufficient for 10 parallel components

# Media files (user uploads)
MEDIA_URL = '/media/'
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')

# Cache configuration - Using database cache instead of Redis
CACHES = {
    'default': {
        'BACKEND': 'django.core.cache.backends.db.DatabaseCache',
        'LOCATION': 'django_cache_table',
    }
}

