from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import (
    SubscriptionPlanViewSet, UserSubscriptionView,
    SubscriptionHistoryView, CreditPackageViewSet,
    CreditPurchaseView, CreditPurchaseHistoryView,
    ChangePlanView, CancelSubscriptionView, ReactivateSubscriptionView,
    SubscriptionCheckoutView, SubscriptionCustomerPortalView,
    SubscriptionCheckoutSuccessView, StripeWebhookView, CreditPurchaseSuccessView
)

# Create a router for ViewSets
router = DefaultRouter()
router.register(r'plans', SubscriptionPlanViewSet)
router.register(r'credits/packages', CreditPackageViewSet)

urlpatterns = [
    # Include router URLs
    path('', include(router.urls)),
    
    # Subscription endpoints
    path('me/', UserSubscriptionView.as_view(), name='my-subscription'),
    path('history/', SubscriptionHistoryView.as_view(), name='subscription-history'),
    path('change/', ChangePlanView.as_view(), name='change-plan'),
    path('cancel/', CancelSubscriptionView.as_view(), name='cancel-subscription'),
    path('reactivate/', ReactivateSubscriptionView.as_view(), name='reactivate-subscription'),
    
    # Credit purchase endpoints
    path('credits/purchase/', CreditPurchaseView.as_view(), name='credit-purchase'),
    path('credits/history/', CreditPurchaseHistoryView.as_view(), name='credit-purchase-history'),
    path('credits/purchase/success/', CreditPurchaseSuccessView.as_view(), name='credit-purchase-success'),
    path('credits/purchase/success/<uuid:purchase_id>/', CreditPurchaseSuccessView.as_view(), name='credit-purchase-success-with-id'),
    path('credits/purchase/success/<uuid:purchase_id>/<str:session_id>/', CreditPurchaseSuccessView.as_view(), name='credit-purchase-success-with-session'),
    
    # Stripe integration endpoints
    path('checkout/', SubscriptionCheckoutView.as_view(), name='subscription-checkout'),
    path('customer-portal/', SubscriptionCustomerPortalView.as_view(), name='customer-portal'),
    path('checkout/success/', SubscriptionCheckoutSuccessView.as_view(), name='checkout-success'),
    path('checkout/success/<str:session_id>/', SubscriptionCheckoutSuccessView.as_view(), name='checkout-success-with-id'),
    
    # Webhook endpoint
    path('webhook/', StripeWebhookView.as_view(), name='stripe-webhook'),
]