"""
Throttling classes for rate limiting authentication endpoints.

This module contains custom throttle classes for different authentication-related
endpoints to prevent abuse and enhance security.
"""

from rest_framework.throttling import AnonRateThrottle, UserRateThrottle


class AuthenticationRateThrottle(AnonRateThrottle):
    """
    Throttle for login and token endpoints.
    
    Limits how frequently unauthenticated users can attempt login 
    or request new tokens to prevent brute force attacks.
    """
    scope = 'auth'


class PasswordResetRateThrottle(AnonRateThrottle):
    """
    Throttle for password reset endpoints.
    
    Limits how frequently password reset requests can be made
    from the same IP address to prevent abuse.
    """
    scope = 'password_reset'


class RegistrationRateThrottle(AnonRateThrottle):
    """
    Throttle for registration endpoints.
    
    Limits how frequently new user accounts can be created
    from the same IP address to prevent spam account creation.
    """
    scope = 'register'


class EmailVerificationRateThrottle(AnonRateThrottle):
    """
    Throttle for email verification endpoints.
    
    Limits how frequently email verification requests can be made
    from the same IP address.
    """
    scope = 'email_verify'


class EmailChangeRateThrottle(UserRateThrottle):
    """
    Throttle for email change endpoints.
    
    Limits how frequently authenticated users can request 
    email changes to prevent abuse.
    """
    scope = 'email_change'


class ProfileRateThrottle(UserRateThrottle):
    """
    Throttle for profile-related operations.
    
    Limits how frequently authenticated users can update
    their profile information to prevent abuse.
    """
    scope = 'profile'