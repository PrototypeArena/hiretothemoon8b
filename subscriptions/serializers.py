from rest_framework import serializers
from .models import (
    SubscriptionPlan, UserSubscription, 
    SubscriptionHistory, CreditPackage, CreditPurchase
)


class SubscriptionPlanSerializer(serializers.ModelSerializer):
    """
    Serializer for subscription plans.
    Used for listing available subscription plans.
    """
    class Meta:
        model = SubscriptionPlan
        fields = [
            'id', 'name', 'plan_type', 'description',
            'price', 'currency', 'billing_cycle',
            'monthly_credits', 'can_access_candidate_analysis',
            'can_access_employer_analysis', 'can_purchase_additional_credits'
        ]
        read_only_fields = fields


class UserSubscriptionSerializer(serializers.ModelSerializer):
    """
    Serializer for user subscriptions.
    Used for retrieving the current user's subscription.
    """
    plan = SubscriptionPlanSerializer(read_only=True)
    available_subscription_credits = serializers.IntegerField(read_only=True)
    available_purchased_credits = serializers.IntegerField(read_only=True)
    total_available_credits = serializers.IntegerField(read_only=True)
    is_active = serializers.BooleanField(read_only=True)
    
    class Meta:
        model = UserSubscription
        fields = [
            'id', 'plan', 'status',
            'current_period_credits', 'current_period_credits_used',
            'purchased_credits', 'purchased_credits_used',
            'available_subscription_credits', 'available_purchased_credits',
            'total_available_credits', 'is_active',
            'start_date', 'current_period_start', 'current_period_end',
            'canceled_at'
        ]
        read_only_fields = fields


class SubscriptionHistorySerializer(serializers.ModelSerializer):
    """
    Serializer for subscription history.
    Used for retrieving subscription history records.
    """
    from_plan_name = serializers.SerializerMethodField()
    to_plan_name = serializers.SerializerMethodField()
    
    class Meta:
        model = SubscriptionHistory
        fields = [
            'id', 'action', 'timestamp',
            'from_plan_name', 'to_plan_name',
            'from_status', 'to_status',
            'credits_affected', 'details'
        ]
        read_only_fields = fields
    
    def get_from_plan_name(self, obj):
        return obj.from_plan.name if obj.from_plan else None
    
    def get_to_plan_name(self, obj):
        return obj.to_plan.name if obj.to_plan else None


class CreditPackageSerializer(serializers.ModelSerializer):
    """
    Serializer for credit packages.
    Used for listing available credit packages for purchase.
    """
    class Meta:
        model = CreditPackage
        fields = [
            'id', 'name', 'description',
            'credits', 'price', 'currency'
        ]
        read_only_fields = fields


class CreditPurchaseSerializer(serializers.ModelSerializer):
    """
    Serializer for credit purchases.
    Used for retrieving purchase history and creating new purchases.
    """
    package_name = serializers.SerializerMethodField(read_only=True)
    
    class Meta:
        model = CreditPurchase
        fields = [
            'id', 'package', 'package_name',
            'credits', 'amount_paid', 'currency',
            'status', 'purchased_at', 'completed_at',
            'receipt_url'
        ]
        read_only_fields = [
            'id', 'credits', 'amount_paid', 'currency',
            'status', 'purchased_at', 'completed_at',
            'receipt_url', 'package_name'
        ]
    
    def get_package_name(self, obj):
        return obj.package.name if obj.package else None


class CreateCreditPurchaseSerializer(serializers.Serializer):
    """
    Serializer for creating a new credit purchase.
    Used to initiate the Stripe checkout process.
    """
    package_id = serializers.UUIDField(required=True)
    success_url = serializers.URLField(required=False)
    cancel_url = serializers.URLField(required=False)
    
    def validate_package_id(self, value):
        try:
            package = CreditPackage.objects.get(id=value, is_active=True)
            return value
        except CreditPackage.DoesNotExist:
            raise serializers.ValidationError("Invalid or inactive credit package.")


class ChangePlanSerializer(serializers.Serializer):
    """
    Serializer for changing a user's subscription plan.
    Used to validate the plan ID and initiate the Stripe checkout process for plan changes.
    """
    plan_id = serializers.UUIDField(required=True)
    
    def validate_plan_id(self, value):
        try:
            plan = SubscriptionPlan.objects.get(id=value, is_active=True)
            return value
        except SubscriptionPlan.DoesNotExist:
            raise serializers.ValidationError("Invalid or inactive subscription plan.")
            
    def validate(self, data):
        """
        Validate that the plan change is allowed.
        - User must have an existing subscription
        - The new plan must be different from the current plan
        """
        request = self.context.get('request')
        if not request or not request.user:
            raise serializers.ValidationError("Authentication required")
            
        try:
            # Get current subscription
            current_subscription = UserSubscription.objects.get(user=request.user)
            
            # Get new plan
            new_plan = SubscriptionPlan.objects.get(id=data['plan_id'])
            
            # Check if the new plan is the same as the current plan
            if current_subscription.plan.id == new_plan.id:
                raise serializers.ValidationError("The selected plan is already your current subscription plan.")
                
            # Add the current subscription and new plan to the validated data for easy access
            data['current_subscription'] = current_subscription
            data['new_plan'] = new_plan
            
            return data
        except UserSubscription.DoesNotExist:
            raise serializers.ValidationError("You do not have an active subscription.")
        except SubscriptionPlan.DoesNotExist:
            raise serializers.ValidationError("Invalid subscription plan.")


class CancelSubscriptionSerializer(serializers.Serializer):
    """
    Serializer for canceling a user's subscription.
    No fields are required, but validation ensures the user has an active subscription.
    """
    def validate(self, data):
        """
        Validate that the subscription can be canceled.
        - User must have an existing subscription
        - The subscription status must be 'Active'
        """
        request = self.context.get('request')
        if not request or not request.user:
            raise serializers.ValidationError("Authentication required")
            
        try:
            # Get current subscription
            subscription = UserSubscription.objects.get(user=request.user)
            
            # Check if the subscription is already canceled
            if subscription.status != 'Active':
                raise serializers.ValidationError("Your subscription is not active.")
                
            # Add the subscription to the validated data for easy access
            data['subscription'] = subscription
            
            return data
        except UserSubscription.DoesNotExist:
            raise serializers.ValidationError("You do not have an active subscription.")


class ReactivateSubscriptionSerializer(serializers.Serializer):
    """
    Serializer for reactivating a canceled subscription.
    No fields are required, but validation ensures the user has a canceled subscription.
    """
    def validate(self, data):
        """
        Validate that the subscription can be reactivated.
        - User must have an existing subscription
        - The subscription status must be 'Canceled'
        """
        request = self.context.get('request')
        if not request or not request.user:
            raise serializers.ValidationError("Authentication required")
            
        try:
            # Get current subscription
            subscription = UserSubscription.objects.get(user=request.user)
            
            # Check if the subscription is canceled
            if subscription.status != 'Canceled':
                raise serializers.ValidationError("Your subscription is not canceled.")
                
            # Add the subscription to the validated data for easy access
            data['subscription'] = subscription
            
            return data
        except UserSubscription.DoesNotExist:
            raise serializers.ValidationError("You do not have a subscription.")


class CreateSubscriptionCheckoutSerializer(serializers.Serializer):
    """
    Serializer for creating a new subscription checkout session.
    Used to initiate the Stripe checkout process for a new subscription.
    """
    plan_id = serializers.UUIDField(required=True)
    success_url = serializers.URLField(required=True)
    cancel_url = serializers.URLField(required=True)
    
    def validate_plan_id(self, value):
        """
        Validate that the plan ID is for an active plan.
        """
        try:
            plan = SubscriptionPlan.objects.get(id=value, is_active=True)
            return value
        except SubscriptionPlan.DoesNotExist:
            raise serializers.ValidationError("Invalid or inactive subscription plan.")
    
    def validate(self, data):
        """
        Validate that the user doesn't already have an active subscription.
        """
        request = self.context.get('request')
        if not request or not request.user:
            raise serializers.ValidationError("Authentication required")
        
        # Check if user already has an active subscription
        if UserSubscription.objects.filter(user=request.user, status='Active').exists():
            raise serializers.ValidationError("You already have an active subscription. To change plans, use the plan change API.")
        
        # Get plan for easy access
        plan = SubscriptionPlan.objects.get(id=data['plan_id'])
        data['plan'] = plan
        
        return data


class CustomerPortalSessionSerializer(serializers.Serializer):
    """
    Serializer for creating a Stripe Customer Portal session.
    Used to allow customers to manage their subscriptions directly in Stripe.
    """
    return_url = serializers.URLField(required=True)
    
    def validate(self, data):
        """
        Validate that the user has a Stripe customer ID.
        """
        request = self.context.get('request')
        if not request or not request.user:
            raise serializers.ValidationError("Authentication required")
        
        # Check if user has a Stripe customer ID
        if not request.user.stripe_customer_id:
            raise serializers.ValidationError("You don't have a Stripe customer account yet.")
        
        return data