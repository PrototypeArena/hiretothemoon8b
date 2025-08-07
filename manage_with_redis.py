#!/usr/bin/env python
"""
Custom manage.py wrapper that checks for Redis availability before starting Django.
"""
import os
import sys
import subprocess
import time

def check_redis():
    """Check if Redis is running and try to start it if not."""
    try:
        import redis
        # Try to connect to Redis
        r = redis.Redis(host='localhost', port=6379, db=0)
        # Ping Redis to see if it's responding
        r.ping()
        print("✅ Redis connection successful")
        return True
    except Exception as e:
        print(f"❌ Redis connection error: {str(e)}")
        
        # Try to start Redis using the check_redis.py script
        scripts_dir = os.path.join(os.path.dirname(__file__), 'scripts')
        check_redis_script = os.path.join(scripts_dir, 'check_redis.py')
        
        if os.path.exists(check_redis_script):
            print("🔄 Attempting to start Redis...")
            try:
                result = subprocess.run([sys.executable, check_redis_script], 
                                       capture_output=True, text=True)
                print(result.stdout)
                
                if result.returncode != 0:
                    print(f"❌ Failed to start Redis: {result.stderr}")
                    return False
                
                # Check connection again
                try:
                    r = redis.Redis(host='localhost', port=6379, db=0)
                    r.ping()
                    print("✅ Redis started successfully")
                    return True
                except:
                    return False
            except Exception as start_error:
                print(f"❌ Error running Redis check script: {str(start_error)}")
                return False
        else:
            print(f"❌ Redis check script not found at {check_redis_script}")
            return False

def main():
    """Run Django's manage.py with Redis check."""
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'hire_to_the_moon.settings')
    
    # Check Redis before starting Django
    redis_available = check_redis()
    if not redis_available:
        print("\n⚠️ WARNING: Redis is not available. Some features like background tasks and analysis processing may not work correctly.")
        proceed = input("Do you want to proceed without Redis? (y/n): ")
        if proceed.lower() != 'y':
            print("Exiting...")
            sys.exit(1)
    
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    
    execute_from_command_line(sys.argv)

if __name__ == '__main__':
    main()