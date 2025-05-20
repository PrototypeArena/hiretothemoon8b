from django.contrib import admin
from .models import CreditTransaction, CreditBalance, CreditReservation


@admin.register(CreditTransaction)
class CreditTransactionAdmin(admin.ModelAdmin):
    list_display = (
        'user', 'transaction_type', 'credit_source', 'amount',
        'status', 'created_at'
    )
    list_filter = (
        'transaction_type', 'credit_source', 'status', 'created_at'
    )
    search_fields = ('user__email', 'description')
    readonly_fields = ('id', 'created_at', 'updated_at')
    fieldsets = (
        ('User Information', {
            'fields': ('user', 'subscription')
        }),
        ('Transaction Details', {
            'fields': ('transaction_type', 'credit_source', 'amount', 'description', 'status')
        }),
        ('Tracking', {
            'fields': ('reference_id', 'created_at', 'updated_at')
        }),
        ('Additional Details', {
            'fields': ('details',),
            'classes': ('collapse',)
        })
    )


@admin.register(CreditBalance)
class CreditBalanceAdmin(admin.ModelAdmin):
    list_display = (
        'user', 'subscription_credits_total', 'subscription_credits_used',
        'subscription_credits_reserved', 'purchased_credits_total',
        'purchased_credits_used', 'purchased_credits_reserved',
        'total_available_credits', 'last_updated'
    )
    search_fields = ('user__email',)
    readonly_fields = (
        'id', 'last_updated', 'available_subscription_credits',
        'available_purchased_credits', 'total_available_credits',
        'total_reserved_credits'
    )
    fieldsets = (
        ('User Information', {
            'fields': ('user', 'subscription')
        }),
        ('Subscription Credits', {
            'fields': (
                'subscription_credits_total', 'subscription_credits_used',
                'subscription_credits_reserved', 'available_subscription_credits'
            )
        }),
        ('Purchased Credits', {
            'fields': (
                'purchased_credits_total', 'purchased_credits_used',
                'purchased_credits_reserved', 'available_purchased_credits'
            )
        }),
        ('Totals', {
            'fields': ('total_available_credits', 'total_reserved_credits')
        }),
        ('Tracking', {
            'fields': ('last_updated',)
        })
    )


@admin.register(CreditReservation)
class CreditReservationAdmin(admin.ModelAdmin):
    list_display = (
        'user', 'analysis_type', 'total_credits', 'status',
        'created_at', 'expires_at', 'is_expired'
    )
    list_filter = ('analysis_type', 'status', 'created_at')
    search_fields = ('user__email', 'analysis_id')
    readonly_fields = (
        'id', 'created_at', 'updated_at', 'is_expired', 'is_active'
    )
    fieldsets = (
        ('User Information', {
            'fields': ('user', 'subscription')
        }),
        ('Reservation Details', {
            'fields': (
                'analysis_type', 'analysis_id', 'subscription_credits',
                'purchased_credits', 'total_credits', 'status'
            )
        }),
        ('Timestamps', {
            'fields': (
                'created_at', 'updated_at', 'expires_at', 'completed_at',
                'is_expired', 'is_active'
            )
        }),
        ('Transaction', {
            'fields': ('transaction',)
        })
    )