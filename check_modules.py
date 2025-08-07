#!/usr/bin/env python
"""
A simple script to verify all required modules are available
"""
import sys
import importlib

def try_import(module_name):
    try:
        importlib.import_module(module_name)
        return True
    except ImportError as e:
        print(f"Error importing {module_name}: {e}")
        return False

# List of core modules required
core_modules = [
    'django',
    'rest_framework',
    'rest_framework_simplejwt',
    'corsheaders',
    'drf_yasg',
    'django_filters',
    'psycopg2',
    'dotenv',
    'boto3',
    'PyPDF2',
    'pdf2image',
    'pytesseract',
    'docx',
    'magic',
    'celery',
    'redis',
    'stripe',
    'google.generativeai',
    'tenacity',
    'PIL',
    'requests'
]

# Apps in the project
project_apps = [
    'hire_to_the_moon',
    'user_accounts',
    'authentication',
    'audit',
    'subscriptions',
    'credits',
    'analysis',
]

# Check core modules
print("Checking core modules...")
for module in core_modules:
    success = try_import(module)
    print(f"  {module}: {'OK' if success else 'MISSING'}")

# Check project apps
print("\nChecking project apps...")
for app in project_apps:
    success = try_import(app)
    print(f"  {app}: {'OK' if success else 'MISSING'}")

print("\nChecking important submodules...")
try:
    from subscriptions.services import subscription_management
    print("  subscriptions.services.subscription_management: OK")
except ImportError as e:
    print(f"  subscriptions.services.subscription_management: MISSING - {e}")

try:
    from credits.services import CreditService
    print("  credits.services.CreditService: OK")
except ImportError as e:
    print(f"  credits.services.CreditService: MISSING - {e}")

print("\nCheck complete.")