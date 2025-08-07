from django.urls import path, include
from rest_framework.routers import DefaultRouter

from .api import (
    CreditBalanceView,
    CreditHistoryView,
    CreditStatsView,
    CreditPackageView,
    CreditPurchaseView,
    ActiveReservationsView
)
from .api_compat import LegacyCreditBalanceView

app_name = 'credits'

urlpatterns = [
    # Balance endpoint
    path('balance/', LegacyCreditBalanceView.as_view(), name='credit-balance'),
    path('balance-v2/', CreditBalanceView.as_view(), name='credit-balance-v2'),
    
    # History endpoint
    path('history/', CreditHistoryView.as_view(), name='credit-history'),
    
    # Stats endpoint
    path('stats/', CreditStatsView.as_view(), name='credit-stats'),
    
    # Packages endpoint
    path('packages/', CreditPackageView.as_view(), name='credit-packages'),
    
    # Purchase endpoint
    path('purchase/', CreditPurchaseView.as_view(), name='credit-purchase'),
    
    # Active reservations endpoint
    path('reservations/', ActiveReservationsView.as_view(), name='credit-reservations'),
]