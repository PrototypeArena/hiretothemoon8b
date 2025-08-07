from django.db import models
from django.utils import timezone
from django.conf import settings
import uuid
from subscriptions.models import UserSubscription


class CreditTransaction(models.Model):
    """
    Records all credit-related transactions.
    This model serves as an immutable ledger for all credit activities.
    """
    TRANSACTION_TYPE_CHOICES = [
        ('allocation', 'Credit Allocation'),          # Credits added to user account (monthly reset or purchase)
        ('reservation', 'Credit Reservation'),        # Credits reserved for an operation
        ('consumption', 'Credit Consumption'),        # Reserved credits permanently consumed
        ('refund', 'Credit Refund'),                  # Reserved credits returned to balance
        ('expiration', 'Credit Expiration'),          # Credits expired and removed from balance
        ('adjustment', 'Manual Adjustment')           # Manual adjustment by admin
    ]
    
    CREDIT_SOURCE_CHOICES = [
        ('subscription', 'Subscription Credits'),     # Monthly allocated credits
        ('purchased', 'Purchased Credits'),           # Separately purchased credits
        ('mixed', 'Mixed Sources')                    # Both subscription and purchased
    ]
    
    STATUS_CHOICES = [
        ('pending', 'Pending'),                       # Transaction is pending
        ('completed', 'Completed'),                   # Transaction is completed
        ('failed', 'Failed'),                         # Transaction failed
        ('canceled', 'Canceled')                      # Transaction was canceled
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='credit_transactions'
    )
    subscription = models.ForeignKey(
        UserSubscription,
        on_delete=models.SET_NULL,
        related_name='credit_transactions',
        null=True,
        blank=True
    )
    
    # Transaction details
    transaction_type = models.CharField(max_length=20, choices=TRANSACTION_TYPE_CHOICES)
    credit_source = models.CharField(max_length=20, choices=CREDIT_SOURCE_CHOICES)
    amount = models.IntegerField()  # Positive for additions, negative for deductions
    description = models.CharField(max_length=255)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='completed')
    
    # Tracking fields
    reference_id = models.UUIDField(null=True, blank=True)  # For linking related transactions
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    
    # Details
    details = models.JSONField(null=True, blank=True)  # For additional metadata
    
    class Meta:
        db_table = 'credit_transactions'
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['subscription']),
            models.Index(fields=['transaction_type']),
            models.Index(fields=['credit_source']),
            models.Index(fields=['created_at']),
            models.Index(fields=['reference_id']),
            models.Index(fields=['status']),
        ]
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.email} - {self.transaction_type} - {self.amount} credits"


class CreditBalance(models.Model):
    """
    Denormalized model for quick balance lookups.
    This model contains the current credit balances for a user, calculated from transactions.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='credit_balance'
    )
    subscription = models.OneToOneField(
        UserSubscription,
        on_delete=models.SET_NULL,
        related_name='credit_balance',
        null=True,
        blank=True
    )
    
    # Balance details
    subscription_credits_total = models.PositiveIntegerField(default=0)
    subscription_credits_used = models.PositiveIntegerField(default=0)
    subscription_credits_reserved = models.PositiveIntegerField(default=0)
    
    purchased_credits_total = models.PositiveIntegerField(default=0)
    purchased_credits_used = models.PositiveIntegerField(default=0)
    purchased_credits_reserved = models.PositiveIntegerField(default=0)
    
    # Timestamps
    last_updated = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'credit_balances'
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['subscription']),
        ]
    
    def __str__(self):
        return f"{self.user.email}'s credit balance"
    
    @property
    def available_subscription_credits(self):
        """
        Returns the number of available subscription credits.
        """
        return max(0, self.subscription_credits_total - self.subscription_credits_used - self.subscription_credits_reserved)
    
    @property
    def available_purchased_credits(self):
        """
        Returns the number of available purchased credits.
        """
        return max(0, self.purchased_credits_total - self.purchased_credits_used - self.purchased_credits_reserved)
    
    @property
    def total_available_credits(self):
        """
        Returns the total number of available credits (subscription + purchased).
        """
        return self.available_subscription_credits + self.available_purchased_credits
    
    @property
    def total_reserved_credits(self):
        """
        Returns the total number of reserved credits.
        """
        return self.subscription_credits_reserved + self.purchased_credits_reserved
    
    def save(self, *args, **kwargs):
        """
        Ensure no negative values in PositiveIntegerFields before saving.
        """
        # Ensure all credit fields are non-negative
        self.subscription_credits_total = max(0, self.subscription_credits_total)
        self.subscription_credits_used = max(0, self.subscription_credits_used)
        self.subscription_credits_reserved = max(0, self.subscription_credits_reserved)
        
        self.purchased_credits_total = max(0, self.purchased_credits_total)
        self.purchased_credits_used = max(0, self.purchased_credits_used)
        self.purchased_credits_reserved = max(0, self.purchased_credits_reserved)
        
        super().save(*args, **kwargs)


class CreditReservation(models.Model):
    """
    Active credit reservations for analyses.
    This model tracks credits that are temporarily reserved for ongoing analyses.
    """
    STATUS_CHOICES = [
        ('active', 'Active'),               # Reservation is active
        ('completed', 'Completed'),         # Reservation was completed (credits consumed)
        ('refunded', 'Refunded'),           # Reservation was refunded (credits returned)
        ('expired', 'Expired'),             # Reservation expired (auto-refunded)
        ('failed', 'Failed')                # Reservation failed
    ]
    
    ANALYSIS_TYPE_CHOICES = [
        ('essential', 'Essential Analysis'),  # 1 credit
        ('deep', 'Deep Analysis')             # 5 credits
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='credit_reservations'
    )
    subscription = models.ForeignKey(
        UserSubscription,
        on_delete=models.CASCADE,
        related_name='credit_reservations',
        null=True,
        blank=True
    )
    
    # Reservation details
    analysis_type = models.CharField(max_length=20, choices=ANALYSIS_TYPE_CHOICES)
    analysis_id = models.UUIDField(null=True, blank=True)  # ID of the analysis using these credits
    subscription_credits = models.PositiveIntegerField(default=0)  # Number of subscription credits reserved
    purchased_credits = models.PositiveIntegerField(default=0)     # Number of purchased credits reserved
    total_credits = models.PositiveIntegerField()                  # Total credits reserved
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    
    # Timestamps
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    expires_at = models.DateTimeField()  # When the reservation expires
    completed_at = models.DateTimeField(null=True, blank=True)  # When the reservation was completed
    
    # Transaction tracking
    transaction = models.ForeignKey(
        CreditTransaction,
        on_delete=models.SET_NULL,
        related_name='reservations',
        null=True,
        blank=True
    )
    
    class Meta:
        db_table = 'credit_reservations'
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['subscription']),
            models.Index(fields=['status']),
            models.Index(fields=['analysis_id']),
            models.Index(fields=['created_at']),
            models.Index(fields=['expires_at']),
        ]
        ordering = ['-created_at']
    
    def __str__(self):
        return f"{self.user.email} - {self.analysis_type} - {self.total_credits} credits"
    
    @property
    def is_expired(self):
        """
        Returns whether the reservation has expired.
        """
        return self.expires_at < timezone.now()
    
    @property
    def is_active(self):
        """
        Returns whether the reservation is active.
        """
        return self.status == 'active' and not self.is_expired