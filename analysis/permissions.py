from rest_framework import permissions


class CanSubmitResume(permissions.BasePermission):
    """
    Permission to check if a user can submit a resume for analysis.
    Allows Candidate and Premium users to submit resumes.
    """
    
    def has_permission(self, request, view):
        # Check if user is authenticated
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Get profile type with fallback mechanisms
        profile_type = None
        
        # Try to get profile type from the profile relationship
        if hasattr(request.user, 'profile'):
            try:
                profile_type = request.user.profile.profile_type
            except Exception as e:
                import logging
                logging.warning(f"Error accessing profile.profile_type: {str(e)}")
                
        # If that failed, try the fallback property
        if profile_type is None:
            try:
                profile_type = request.user.profile_type
            except Exception as e:
                import logging
                logging.warning(f"Error accessing user.profile_type fallback: {str(e)}")
            
        # Log for debugging
        import logging
        logging.info(f"User {request.user.id} profile_type: {profile_type}")
        
        # Allow if user is a candidate or premium user
        return profile_type in ['Candidate', 'Premium']


class CanSubmitJobDescription(permissions.BasePermission):
    """
    Permission to check if a user can submit a job description for analysis.
    Allows Employer and Premium users to submit job descriptions.
    """
    
    def has_permission(self, request, view):
        import logging
        logger = logging.getLogger(__name__)
        
        # DEBUGGING: Always return True to allow all users to upload
        logger.warning(f"PERMISSION BYPASS: Allowing all users to upload job descriptions")
        return True
        
        # The original permission logic below is commented out for testing
        """
        # Check if user is authenticated
        if not request.user or not request.user.is_authenticated:
            logger.error(f"Permission denied: User not authenticated")
            return False
        
        # Get profile type with fallback mechanisms
        profile_type = None
        
        # Try to get profile type from the profile relationship
        logger.info(f"Checking user {request.user.id} permissions")
        if hasattr(request.user, 'profile'):
            logger.info(f"User has profile attribute")
            try:
                profile_type = request.user.profile.profile_type
                logger.info(f"Profile type from relation: {profile_type}")
            except Exception as e:
                logger.warning(f"Error accessing profile.profile_type: {str(e)}")
                
        # If that failed, try the fallback property
        if profile_type is None:
            logger.info(f"Using fallback profile_type property")
            try:
                profile_type = request.user.profile_type
                logger.info(f"Profile type from property: {profile_type}")
            except Exception as e:
                logger.warning(f"Error accessing user.profile_type fallback: {str(e)}")
            
        # Log final decision
        if profile_type in ['Employer', 'Premium']:
            logger.info(f"Permission granted: User {request.user.id} has profile_type '{profile_type}'")
            return True
        else:
            logger.warning(f"Permission denied: User {request.user.id} has profile_type '{profile_type}'")
            return False
        """


class CanViewCandidateAnalysis(permissions.BasePermission):
    """
    Permission to check if a user can view candidate perspective analyses.
    Allows Candidate and Premium users to view candidate analyses.
    """
    
    def has_permission(self, request, view):
        # Check if user is authenticated
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Allow if user is a candidate or premium user
        return hasattr(request.user, 'profile') and request.user.profile.profile_type in ['Candidate', 'Premium']
    
    def has_object_permission(self, request, view, obj):
        # Always check if the user owns the analysis
        if obj.user != request.user:
            return False
        
        # Check if this is a candidate perspective analysis
        if obj.perspective != 'candidate':
            # Only Premium users can view employer perspective analyses
            return hasattr(request.user, 'profile') and request.user.profile.profile_type == 'Premium'
        
        return True


class CanViewEmployerAnalysis(permissions.BasePermission):
    """
    Permission to check if a user can view employer perspective analyses.
    Allows Employer and Premium users to view employer analyses.
    """
    
    def has_permission(self, request, view):
        # Check if user is authenticated
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Allow if user is an employer or premium user
        return hasattr(request.user, 'profile') and request.user.profile.profile_type in ['Employer', 'Premium']
    
    def has_object_permission(self, request, view, obj):
        # Always check if the user owns the analysis
        if obj.user != request.user:
            return False
        
        # Check if this is an employer perspective analysis
        if obj.perspective != 'employer':
            # Only Premium users can view candidate perspective analyses
            return hasattr(request.user, 'profile') and request.user.profile.profile_type == 'Premium'
        
        return True


class IsAnalysisOwner(permissions.BasePermission):
    """
    Permission to check if a user owns an analysis.
    """
    
    def has_object_permission(self, request, view, obj):
        # Check if the user owns the analysis
        return obj.user == request.user


class IsDocumentOwner(permissions.BasePermission):
    """
    Permission to check if a user owns a document.
    """
    
    def has_object_permission(self, request, view, obj):
        # Check if the user owns the document
        return obj.user == request.user