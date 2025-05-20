from django.contrib import admin
from .models import (
    SubscriptionPlan, UserSubscription, 
    SubscriptionHistory, CreditPackage, CreditPurchase
)


@admin.register(SubscriptionPlan)
class SubscriptionPlanAdmin(admin.ModelAdmin):
    list_display = (
        'name', 'plan_type', 'price', 'billing_cycle', 
        'monthly_credits', 'is_active'
    )
    list_filter = ('plan_type', 'billing_cycle', 'is_active')
    search_fields = ('name', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Plan Information', {
            'fields': ('name', 'plan_type', 'description', 'is_active')
        }),
        ('Pricing', {
            'fields': ('price', 'currency', 'billing_cycle')
        }),
        ('Features', {
            'fields': (
                'monthly_credits', 'can_access_candidate_analysis',
                'can_access_employer_analysis', 'can_purchase_additional_credits'
            )
        }),
        ('Stripe Integration', {
            'fields': ('stripe_product_id', 'stripe_price_id')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(UserSubscription)
class UserSubscriptionAdmin(admin.ModelAdmin):
    list_display = (
        'user', 'plan', 'status', 'start_date', 
        'current_period_end', 'total_available_credits'
    )
    list_filter = ('status', 'plan__plan_type')
    search_fields = ('user__email', 'stripe_subscription_id')
    readonly_fields = ('created_at', 'updated_at', 'total_available_credits')
    fieldsets = (
        ('User & Plan', {
            'fields': ('user', 'plan')
        }),
        ('Status', {
            'fields': ('status',)
        }),
        ('Credits', {
            'fields': (
                'current_period_credits', 'current_period_credits_used',
                'purchased_credits', 'purchased_credits_used',
                'total_available_credits'
            )
        }),
        ('Subscription Period', {
            'fields': (
                'start_date', 'current_period_start', 'current_period_end',
                'canceled_at', 'ended_at'
            )
        }),
        ('Stripe Integration', {
            'fields': ('stripe_subscription_id', 'stripe_customer_id')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )

    def total_available_credits(self, obj):
        return obj.total_available_credits


@admin.register(SubscriptionHistory)
class SubscriptionHistoryAdmin(admin.ModelAdmin):
    list_display = ('user', 'action', 'timestamp', 'from_plan', 'to_plan')
    list_filter = ('action', 'timestamp')
    search_fields = ('user__email',)
    readonly_fields = ('id', 'timestamp')
    fieldsets = (
        ('Basic Information', {
            'fields': ('user', 'subscription', 'action', 'timestamp')
        }),
        ('Change Details', {
            'fields': ('from_plan', 'to_plan', 'from_status', 'to_status', 'credits_affected')
        }),
        ('Additional Details', {
            'fields': ('details', 'ip_address', 'user_agent')
        })
    )


@admin.register(CreditPackage)
class CreditPackageAdmin(admin.ModelAdmin):
    list_display = ('name', 'credits', 'price', 'currency', 'is_active')
    list_filter = ('is_active',)
    search_fields = ('name', 'description')
    readonly_fields = ('created_at', 'updated_at')
    fieldsets = (
        ('Package Information', {
            'fields': ('name', 'description', 'credits', 'is_active')
        }),
        ('Pricing', {
            'fields': ('price', 'currency')
        }),
        ('Stripe Integration', {
            'fields': ('stripe_product_id', 'stripe_price_id')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        })
    )


@admin.register(CreditPurchase)
class CreditPurchaseAdmin(admin.ModelAdmin):
    list_display = (
        'user', 'package', 'credits', 'amount_paid', 
        'status', 'purchased_at'
    )
    list_filter = ('status', 'purchased_at')
    search_fields = ('user__email', 'payment_intent_id')
    readonly_fields = ('purchased_at', 'completed_at')
    fieldsets = (
        ('Purchase Information', {
            'fields': ('user', 'package', 'credits', 'status')
        }),
        ('Payment Details', {
            'fields': ('amount_paid', 'currency', 'payment_method', 'payment_intent_id', 'receipt_url')
        }),
        ('Timestamps', {
            'fields': ('purchased_at', 'completed_at')
        }),
        ('Additional Details', {
            'fields': ('ip_address', 'user_agent'),
            'classes': ('collapse',)
        })
    )