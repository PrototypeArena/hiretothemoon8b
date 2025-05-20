from django.db import models
from django.utils import timezone
from django.conf import settings
import uuid
from django.core.validators import MinValueValidator

class SubscriptionPlan(models.Model):
    """
    Defines the available subscription plans and their features.
    This model stores the configuration for each subscription tier.
    """
    PLAN_TYPE_CHOICES = [
        ('Candidate', 'Candidate'),
        ('Employer', 'Employer'),
        ('Premium', 'Premium')
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    plan_type = models.CharField(max_length=20, choices=PLAN_TYPE_CHOICES)
    description = models.TextField(blank=True)
    
    # Pricing details
    price = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=3, default='USD')
    billing_cycle = models.CharField(
        max_length=20,
        default='monthly',
        choices=[
            ('monthly', 'Monthly'),
            ('annual', 'Annual')
        ]
    )
    
    # Feature access and limitations
    monthly_credits = models.PositiveIntegerField(default=0)
    can_access_candidate_analysis = models.BooleanField(default=False)
    can_access_employer_analysis = models.BooleanField(default=False)
    can_purchase_additional_credits = models.BooleanField(default=False)
    
    # Stripe integration fields
    stripe_product_id = models.CharField(max_length=100, blank=True, null=True)
    stripe_price_id = models.CharField(max_length=100, blank=True, null=True)
    
    # Tracking fields
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'subscription_plans'
        indexes = [
            models.Index(fields=['plan_type']),
            models.Index(fields=['is_active'])
        ]
        
    def __str__(self):
        return f"{self.name} (${self.price}/{self.billing_cycle})"


class UserSubscription(models.Model):
    """
    Tracks a user's active subscription.
    Links users to their current subscription plan and maintains subscription state.
    """
    STATUS_CHOICES = [
        ('Active', 'Active'),
        ('Past Due', 'Past Due'),
        ('Canceled', 'Canceled'),
        ('Unpaid', 'Unpaid')
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='subscription'
    )
    plan = models.ForeignKey(
        SubscriptionPlan,
        on_delete=models.PROTECT,
        related_name='subscribers'
    )
    
    # Status tracking
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Active')
    
    # Credit tracking
    current_period_credits = models.PositiveIntegerField(default=0)
    current_period_credits_used = models.PositiveIntegerField(default=0)
    purchased_credits = models.PositiveIntegerField(default=0)
    purchased_credits_used = models.PositiveIntegerField(default=0)
    
    # Subscription period tracking
    start_date = models.DateTimeField(default=timezone.now)
    current_period_start = models.DateTimeField(default=timezone.now)
    current_period_end = models.DateTimeField(null=True, blank=True)
    canceled_at = models.DateTimeField(null=True, blank=True)
    ended_at = models.DateTimeField(null=True, blank=True)
    
    # Stripe integration
    stripe_subscription_id = models.CharField(max_length=100, null=True, blank=True)
    stripe_customer_id = models.CharField(max_length=100, null=True, blank=True)
    
    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'user_subscriptions'
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['status']),
            models.Index(fields=['current_period_end']),
            models.Index(fields=['stripe_subscription_id']),
        ]
    
    def __str__(self):
        return f"{self.user.email}'s {self.plan.name} subscription"
    
    @property
    def available_subscription_credits(self):
        """
        Returns the number of available subscription credits.
        """
        return max(0, self.current_period_credits - self.current_period_credits_used)
    
    @property
    def available_purchased_credits(self):
        """
        Returns the number of available purchased credits.
        """
        return max(0, self.purchased_credits - self.purchased_credits_used)
    
    @property
    def total_available_credits(self):
        """
        Returns the total number of available credits (subscription + purchased).
        """
        return self.available_subscription_credits + self.available_purchased_credits
    
    @property
    def is_active(self):
        """
        Returns whether the subscription is currently active.
        """
        return (
            self.status == 'Active' and 
            (self.current_period_end is None or self.current_period_end > timezone.now()) and
            (self.ended_at is None or self.ended_at > timezone.now())
        )


class SubscriptionHistory(models.Model):
    """
    Records a history of subscription changes.
    Provides an audit trail for subscription-related activities.
    """
    ACTION_CHOICES = [
        ('created', 'Subscription Created'),
        ('renewed', 'Subscription Renewed'),
        ('changed', 'Plan Changed'),
        ('canceled', 'Subscription Canceled'),
        ('reactivated', 'Subscription Reactivated'),
        ('payment_failed', 'Payment Failed'),
        ('payment_succeeded', 'Payment Succeeded'),
        ('credits_added', 'Credits Added'),
        ('credits_reset', 'Credits Reset'),
        ('status_changed', 'Status Changed')
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='subscription_history'
    )
    subscription = models.ForeignKey(
        UserSubscription,
        on_delete=models.CASCADE,
        related_name='history',
        null=True
    )
    timestamp = models.DateTimeField(default=timezone.now)
    action = models.CharField(max_length=30, choices=ACTION_CHOICES)
    
    # Details about the change
    from_plan = models.ForeignKey(
        SubscriptionPlan,
        on_delete=models.PROTECT,
        related_name='history_from',
        null=True,
        blank=True
    )
    to_plan = models.ForeignKey(
        SubscriptionPlan,
        on_delete=models.PROTECT,
        related_name='history_to',
        null=True,
        blank=True
    )
    from_status = models.CharField(max_length=20, null=True, blank=True)
    to_status = models.CharField(max_length=20, null=True, blank=True)
    credits_affected = models.IntegerField(null=True, blank=True)
    
    # Additional details
    details = models.JSONField(null=True, blank=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(null=True, blank=True)
    
    class Meta:
        db_table = 'subscription_history'
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['subscription']),
            models.Index(fields=['timestamp']),
            models.Index(fields=['action']),
        ]
        ordering = ['-timestamp']
    
    def __str__(self):
        return f"{self.user.email} - {self.action} - {self.timestamp}"


class CreditPackage(models.Model):
    """
    Defines credit packages available for one-time purchase.
    Premium users can purchase additional credits in packages.
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100)
    description = models.TextField(blank=True)
    credits = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    
    # Pricing
    price = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=3, default='USD')
    
    # Stripe integration
    stripe_product_id = models.CharField(max_length=100, blank=True, null=True)
    stripe_price_id = models.CharField(max_length=100, blank=True, null=True)
    
    # Status and tracking
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        db_table = 'credit_packages'
        indexes = [
            models.Index(fields=['is_active']),
        ]
    
    def __str__(self):
        return f"{self.name} - {self.credits} credits (${self.price})"


class CreditPurchase(models.Model):
    """
    Records credit package purchases.
    Tracks one-time credit purchases made by premium users.
    """
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('completed', 'Completed'),
        ('failed', 'Failed'),
        ('refunded', 'Refunded')
    ]
    
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='credit_purchases'
    )
    package = models.ForeignKey(
        CreditPackage,
        on_delete=models.PROTECT,
        related_name='purchases'
    )
    
    # Purchase details
    credits = models.PositiveIntegerField()
    amount_paid = models.DecimalField(max_digits=10, decimal_places=2)
    currency = models.CharField(max_length=3, default='USD')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    
    # Payment tracking
    payment_intent_id = models.CharField(max_length=100, null=True, blank=True)
    payment_method = models.CharField(max_length=100, null=True, blank=True)
    receipt_url = models.URLField(max_length=500, null=True, blank=True)
    
    # Timestamps
    purchased_at = models.DateTimeField(default=timezone.now)
    completed_at = models.DateTimeField(null=True, blank=True)
    
    # Additional details
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(null=True, blank=True)
    
    class Meta:
        db_table = 'credit_purchases'
        indexes = [
            models.Index(fields=['user']),
            models.Index(fields=['status']),
            models.Index(fields=['purchased_at']),
            models.Index(fields=['payment_intent_id']),
        ]
        ordering = ['-purchased_at']
    
    def __str__(self):
        return f"{self.user.email} - {self.credits} credits - {self.status}"