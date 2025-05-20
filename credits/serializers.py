from rest_framework import serializers
from .models import CreditTransaction, CreditBalance, CreditReservation
from django.conf import settings


class CreditTransactionSerializer(serializers.ModelSerializer):
    """
    Serializer for credit transactions with detailed information.
    """
    class Meta:
        model = CreditTransaction
        fields = [
            'id',
            'transaction_type',
            'credit_source',
            'amount',
            'description',
            'status',
            'created_at',
            'updated_at',
            'reference_id',
            'details',
        ]
        read_only_fields = fields


class CreditBalanceSerializer(serializers.ModelSerializer):
    """
    Serializer for credit balance with detailed breakdown.
    """
    # Add calculated fields
    available_subscription_credits = serializers.SerializerMethodField()
    available_purchased_credits = serializers.SerializerMethodField()
    total_available_credits = serializers.SerializerMethodField()
    total_reserved_credits = serializers.SerializerMethodField()
    
    class Meta:
        model = CreditBalance
        fields = [
            'id',
            'subscription_credits_total',
            'subscription_credits_used',
            'subscription_credits_reserved',
            'purchased_credits_total',
            'purchased_credits_used',
            'purchased_credits_reserved',
            'available_subscription_credits',
            'available_purchased_credits',
            'total_available_credits',
            'total_reserved_credits',
            'last_updated',
        ]
        read_only_fields = fields
    
    def get_available_subscription_credits(self, obj):
        return obj.available_subscription_credits
    
    def get_available_purchased_credits(self, obj):
        return obj.available_purchased_credits
    
    def get_total_available_credits(self, obj):
        return obj.total_available_credits
    
    def get_total_reserved_credits(self, obj):
        return obj.total_reserved_credits


class CreditReservationSerializer(serializers.ModelSerializer):
    """
    Serializer for credit reservations.
    """
    is_expired = serializers.SerializerMethodField()
    
    class Meta:
        model = CreditReservation
        fields = [
            'id',
            'analysis_type',
            'analysis_id',
            'subscription_credits',
            'purchased_credits',
            'total_credits',
            'status',
            'created_at',
            'updated_at',
            'expires_at',
            'completed_at',
            'is_expired',
        ]
        read_only_fields = fields
    
    def get_is_expired(self, obj):
        return obj.is_expired


class CreditPackageSerializer(serializers.Serializer):
    """
    Serializer for available credit packages.
    """
    id = serializers.CharField(read_only=True)
    name = serializers.CharField(read_only=True)
    credits = serializers.IntegerField(read_only=True)
    price = serializers.DecimalField(max_digits=10, decimal_places=2, read_only=True)
    
    @staticmethod
    def get_credit_packages():
        """
        Get all available credit packages from settings.
        """
        packages = []
        
        # Get packages from settings
        stripe_products = getattr(settings, 'STRIPE_PRODUCTS', {})
        credit_packages = stripe_products.get('credit_packages', {})
        
        for package_id, package_data in credit_packages.items():
            packages.append({
                'id': package_id,
                'name': package_id.capitalize(),
                'credits': package_data.get('credits', 0),
                'price_id': package_data.get('price_id', ''),
                'product_id': package_data.get('product_id', ''),
            })
        
        return packages


class CreditPurchaseSerializer(serializers.Serializer):
    """
    Serializer for credit package purchase requests.
    """
    package_id = serializers.CharField(
        required=True, 
        help_text="ID of the credit package to purchase (small, medium, large)"
    )
    
    def validate_package_id(self, value):
        """
        Validate that the package ID exists.
        """
        packages = CreditPackageSerializer.get_credit_packages()
        valid_package_ids = [pkg['id'] for pkg in packages]
        
        if value not in valid_package_ids:
            raise serializers.ValidationError(
                f"Invalid package_id. Must be one of: {', '.join(valid_package_ids)}"
            )
        
        return value


class CreditStatsSerializer(serializers.Serializer):
    """
    Serializer for credit usage statistics.
    """
    period = serializers.DictField(read_only=True)
    credits_received = serializers.DictField(read_only=True)
    credits_used = serializers.DictField(read_only=True)
    current_balance = serializers.DictField(read_only=True)