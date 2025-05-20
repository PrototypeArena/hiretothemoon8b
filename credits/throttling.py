from rest_framework.throttling import UserRateThrottle


class CreditBalanceRateThrottle(UserRateThrottle):
    """
    Throttle for credit balance endpoint.
    Allows more frequent access to the balance endpoint.
    """
    rate = '60/minute'
    scope = 'credit_balance'


class CreditHistoryRateThrottle(UserRateThrottle):
    """
    Throttle for credit history endpoint.
    """
    rate = '30/minute'
    scope = 'credit_history'


class CreditPurchaseRateThrottle(UserRateThrottle):
    """
    Throttle for credit purchase endpoint.
    More restrictive to prevent abuse.
    """
    rate = '10/minute'
    scope = 'credit_purchase'