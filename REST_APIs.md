# Hire to the Moon REST API Documentation

## Overview

This document provides a comprehensive list of all REST API endpoints in the Hire to the Moon application, including both implemented endpoints and those that are expected but not yet implemented. The document is organized by functional area and includes endpoint paths, methods, request/response formats, and authorization requirements.

## Authentication & Authorization APIs

### Implemented Endpoints

| Endpoint | Method | Description | Authentication | Request Body | Response |
|----------|--------|-------------|----------------|--------------|----------|
| `/api/v1/accounts/register/` | POST | Register a new user account | No | `email`, `password`, `full_name`, `profile_type` | User ID and success message |
| `/api/v1/accounts/verify-email/` | POST | Verify email with code | No | `email`, `code` | Success message |
| `/api/v1/accounts/resend-verification/` | POST | Resend verification email | No | `email` | Success message |
| `/api/v1/accounts/accept-terms/` | POST | Accept terms and conditions | Yes | None | Success message |
| `/api/v1/auth/login/` | POST | Authenticate user and get tokens | No | `email`, `password` | `access_token`, `refresh_token`, `user_id` |
| `/api/v1/auth/logout/` | POST | Invalidate refresh token | Yes | `refresh_token` | Success message |
| `/api/v1/auth/logout-all/` | POST | Invalidate all user's refresh tokens | Yes | None | Success message, device count |
| `/api/v1/auth/token/refresh/` | POST | Get new access token | No | `refresh_token` | `access_token`, `refresh_token` |
| `/api/v1/auth/token/verify/` | POST | Verify token validity | No | JWT token | Success response or error |
| `/api/v1/auth/forgot-password/` | POST | Request password reset code | No | `email` | Success message |
| `/api/v1/auth/reset-password/` | POST | Reset password with code | No | `email`, `code`, `new_password` | Success message |
| `/api/v1/auth/change-password/` | POST | Change password for authenticated user | Yes | `current_password`, `new_password` | Success message |

### Missing Authentication & Authorization Endpoints

| Endpoint | Method | Description | Priority |
|----------|--------|-------------|----------|
| `/api/v1/auth/me/` | GET | Get current user profile | High |
| `/api/v1/auth/check-email/` | POST | Check if email exists (for registration) | Medium |
| `/api/v1/accounts/update-email/` | POST | Request email change | High |
| `/api/v1/accounts/verify-email-change/` | POST | Verify new email with code | High |
| `/api/v1/accounts/deactivate/` | POST | Deactivate user account | Medium |
| `/api/v1/auth/sessions/` | GET | List active sessions | Medium |
| `/api/v1/auth/sessions/{id}/terminate/` | POST | Terminate specific session | Medium |
| `/api/v1/auth/social/` | POST | Social login/registration | Low |

## User Profile APIs

### Missing User Profile Endpoints

| Endpoint | Method | Description | Priority |
|----------|--------|-------------|----------|
| `/api/v1/profiles/me/` | GET | Get current user's full profile | High |
| `/api/v1/profiles/me/` | PATCH | Update current user's profile | High |
| `/api/v1/profiles/upload-avatar/` | POST | Upload profile picture | Medium |
| `/api/v1/profiles/preferences/` | GET/PUT | Get/Update notification preferences | Medium |
| `/api/v1/profiles/me/employer/` | GET/PUT | Get/Update employer profile fields | High |
| `/api/v1/profiles/me/candidate/` | GET/PUT | Get/Update candidate profile fields | High |

## Security & Compliance

### Missing Security Endpoints

| Endpoint | Method | Description | Priority |
|----------|--------|-------------|----------|
| `/api/v1/accounts/privacy-settings/` | GET/PUT | Get/Update privacy settings | Medium |
| `/api/v1/activity/recent/` | GET | Get recent account activity | Medium |
| `/api/v1/auth/enable-2fa/` | POST | Enable two-factor authentication | Low |
| `/api/v1/auth/disable-2fa/` | POST | Disable two-factor authentication | Low |
| `/api/v1/auth/verify-2fa/` | POST | Verify 2FA code during login | Low |

## API Consistency Issues

1. The `/api/v1/accounts/accept-terms/` endpoint requires authentication, but other account-related endpoints do not. Consider moving authentication-required endpoints to a consistent pattern.

2. Some endpoints don't follow consistent error response formatting. All endpoints should return consistent error structures.

3. No consistent endpoint for retrieving user profile data ("/me" endpoint) which would be essential for the frontend.

4. Email change functionality is missing but required for complete account management.

5. The authentication endpoints properly implement audit logging but there's no API to retrieve this information for users to review their account activity.

## Rate Limiting & Security Recommendations

1. Implement rate limiting on the following sensitive endpoints:
   - `/api/v1/accounts/register/`
   - `/api/v1/accounts/verify-email/`
   - `/api/v1/accounts/resend-verification/`
   - `/api/v1/auth/login/`
   - `/api/v1/auth/forgot-password/`
   - `/api/v1/auth/reset-password/`

2. Add CSRF protection for all non-GET endpoints.

3. Add proper security headers to all API responses.

4. Consider adding endpoint-specific request validation middleware for consistent input validation.

5. Implement token blacklisting for immediate invalidation of compromised tokens.

## Next Steps

The following API implementations should be prioritized to ensure a complete and coherent user experience:

1. User profile retrieval and update endpoints
2. Email change functionality
3. User "me" endpoint for getting current authenticated user's details
4. Session management capabilities for security

These endpoints are essential for basic user account management and should be implemented before moving on to more specialized features.