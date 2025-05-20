from rest_framework import permissions


class IsPremiumUser(permissions.BasePermission):
    """
    Permission to only allow premium users to access the view.
    """
    
    def has_permission(self, request, view):
        """
        Check if user is a premium user.
        """
        # Check if user is authenticated
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Check if user is premium
        # This assumes that the user model has a profile_type field
        return request.user.profile_type == 'Premium'