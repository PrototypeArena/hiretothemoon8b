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
        
        # Allow if user is a candidate or premium user
        return request.user.profile_type in ['Candidate', 'Premium']


class CanSubmitJobDescription(permissions.BasePermission):
    """
    Permission to check if a user can submit a job description for analysis.
    Allows Employer and Premium users to submit job descriptions.
    """
    
    def has_permission(self, request, view):
        # Check if user is authenticated
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Allow if user is an employer or premium user
        return request.user.profile_type in ['Employer', 'Premium']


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
        return request.user.profile_type in ['Candidate', 'Premium']
    
    def has_object_permission(self, request, view, obj):
        # Always check if the user owns the analysis
        if obj.user != request.user:
            return False
        
        # Check if this is a candidate perspective analysis
        if obj.perspective != 'candidate':
            # Only Premium users can view employer perspective analyses
            return request.user.profile_type == 'Premium'
        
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
        return request.user.profile_type in ['Employer', 'Premium']
    
    def has_object_permission(self, request, view, obj):
        # Always check if the user owns the analysis
        if obj.user != request.user:
            return False
        
        # Check if this is an employer perspective analysis
        if obj.perspective != 'employer':
            # Only Premium users can view candidate perspective analyses
            return request.user.profile_type == 'Premium'
        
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