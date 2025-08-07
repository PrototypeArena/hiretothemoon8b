from django.db import models
from django.contrib.auth.models import AbstractBaseUser, PermissionsMixin, BaseUserManager
from django.utils import timezone


class UserManager(BaseUserManager):
    """
    Custom manager for the User model. Provides methods for creating
    regular users and superusers (admins).
    """

    def create_user(self, email, password=None, **extra_fields):
        """
        Creates and saves a User with the given email and password.
        """
        if not email:
            raise ValueError('The Email field must be set')

        # Normalize email (lowercase domain part)
        email = self.normalize_email(email)

        # Create user instance
        user = self.model(email=email, **extra_fields)

        # Set password (handles hashing)
        user.set_password(password)

        # Save user to database
        user.save(using=self._db)
        return user

    def create_superuser(self, email, password=None, **extra_fields):
        """
        Creates and saves a superuser (admin) with the given email and password.
        """
        # Set admin flag to True
        extra_fields.setdefault('is_admin', True)

        # Create regular user with admin flag
        return self.create_user(email, password, **extra_fields)


class User(AbstractBaseUser, PermissionsMixin):
    """
    Custom User model that uses email as the unique identifier
    instead of username. Matches the 'users' table in the database schema.
    """
    # Primary key and identification fields
    id = models.BigAutoField(primary_key=True)
    email = models.EmailField(max_length=255, unique=True)
    password = models.CharField(max_length=255)

    # Account status fields
    created_at = models.DateTimeField(auto_now_add=True)
    last_login = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)  # Can log in
    is_deleted = models.BooleanField(default=False)  # Soft delete flag
    account_status = models.CharField(
        max_length=20,
        default='Active',
        choices=[('Active', 'Active'), ('Suspended', 'Suspended'), ('Closed', 'Closed')]
    )

    # Subscription status field - added for subscription management
    subscription_status = models.CharField(
        max_length=20,
        default='Active',
        choices=[
            ('Active', 'Active'),
            ('Past Due', 'Past Due'),
            ('Canceled', 'Canceled'),
            ('Unpaid', 'Unpaid')
        ]
    )

    # Email verification fields
    email_verified = models.BooleanField(default=False)
    verification_sent_at = models.DateTimeField(null=True, blank=True)

    # Security fields
    failed_login_attempts = models.IntegerField(default=0)
    last_failed_login = models.DateTimeField(null=True, blank=True)
    lock_until = models.DateTimeField(null=True, blank=True)

    # Terms and conditions
    terms_accepted = models.BooleanField(default=False)
    terms_accepted_at = models.DateTimeField(null=True, blank=True)

    # Payment processing
    stripe_customer_id = models.CharField(max_length=255, null=True, blank=True, help_text='Stripe customer ID for payment processing')

    # Admin status
    is_admin = models.BooleanField(default=False)

    # Set email as the username field
    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = []  # Email is already required as USERNAME_FIELD

    # Use our custom manager
    objects = UserManager()

    class Meta:
        db_table = 'users'  # Match existing database table name

    @property
    def is_staff(self):
        """
        Is this user a staff member (i.e., has admin site access)?
        Equals to is_admin for this model.
        """
        return self.is_admin

    @property
    def profile_type(self):
        """
        Helper property to safely get the user's profile type.
        Used as a fallback in permission checks when the profile relationship
        might not be working correctly.
        """
        try:
            if hasattr(self, 'profile') and self.profile is not None:
                return self.profile.profile_type
            
            # Default to 'Candidate' if no profile type can be determined
            import logging
            logging.warning(f"No profile found for user {self.id}, defaulting to 'Candidate'")
            return 'Candidate'
        except Exception:
            import logging
            logging.exception(f"Error accessing profile_type for user {self.id}")
            return 'Candidate'

    def has_perm(self, perm, obj=None):
        """
        Does the user have a specific permission?
        Admins have all permissions.
        """
        return self.is_admin

    def has_module_perms(self, app_label):
        """
        Does the user have permissions to view the app `app_label`?
        Admins have access to all apps.
        """
        return self.is_admin


class UserProfile(models.Model):
    """
    Profile information for each user.
    The profile_type is determined by the user's subscription.
    This matches the 'user_profiles' table in the database schema.
    
    This model contains both common profile fields and specific fields for
    Candidate and Employer profiles to simplify the database schema.
    """
    id = models.BigAutoField(primary_key=True)
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile')
    full_name = models.CharField(max_length=150, blank=True, null=True)
    phone_number = models.CharField(max_length=20, blank=True, null=True)
    profile_picture_url = models.URLField(max_length=255, blank=True, null=True)
    
    # Profile preferences
    notification_email = models.BooleanField(default=True)
    notification_sms = models.BooleanField(default=False)
    timezone = models.CharField(max_length=50, default='UTC')
    language_preference = models.CharField(max_length=10, default='en')

    # Profile type based on subscription
    # Note: This will be set by the system based on user's subscription
    profile_type = models.CharField(
        max_length=20,
        choices=[
            ('Candidate', 'Candidate'),
            ('Employer', 'Employer'),
            ('Premium', 'Premium')
        ]
    )
    
    # Candidate-specific fields
    # These fields will only be used if profile_type is 'Candidate' or 'Premium'
    resume_url = models.URLField(max_length=255, blank=True, null=True)
    current_position = models.CharField(max_length=100, blank=True, null=True)
    years_experience = models.PositiveSmallIntegerField(blank=True, null=True)
    education_level = models.CharField(max_length=50, blank=True, null=True)
    skills = models.JSONField(blank=True, null=True)  # List of skills as JSON
    
    # Employer-specific fields
    # These fields will only be used if profile_type is 'Employer' or 'Premium'
    company_name = models.CharField(max_length=100, blank=True, null=True)
    company_size = models.CharField(max_length=50, blank=True, null=True)
    company_industry = models.CharField(max_length=100, blank=True, null=True)
    company_website = models.URLField(max_length=255, blank=True, null=True)
    hiring_roles = models.JSONField(blank=True, null=True)  # List of roles as JSON

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'user_profiles'  # Match existing database table name
        constraints = [
            models.UniqueConstraint(fields=['user'], name='unique_user_profile')
        ]

    def __str__(self):
        return f"{self.full_name} ({self.user.email}) - {self.profile_type}"