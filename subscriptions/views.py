from rest_framework import status, viewsets, views, permissions, generics
from rest_framework.response import Response
from rest_framework.decorators import action
from .models import (
    SubscriptionPlan, UserSubscription, 
    SubscriptionHistory, CreditPackage, CreditPurchase
)
from .serializers import (
    SubscriptionPlanSerializer, UserSubscriptionSerializer,
    SubscriptionHistorySerializer, CreditPackageSerializer,
    CreditPurchaseSerializer, CreateCreditPurchaseSerializer,
    ChangePlanSerializer, CancelSubscriptionSerializer, ReactivateSubscriptionSerializer,
    CreateSubscriptionCheckoutSerializer, CustomerPortalSessionSerializer
)
from .services import (
    change_subscription_plan, cancel_subscription, reactivate_subscription
)
from .services.stripe_service import StripeSubscriptionService, StripeCustomerService, StripePaymentService, DEVELOPMENT_MODE
from django.shortcuts import get_object_or_404
from django.contrib.auth import get_user_model
from django.utils import timezone
from django.conf import settings
from audit.models import AuthAuditLog
import stripe
import json
import logging

# Create logger
logger = logging.getLogger('subscriptions.views')

User = get_user_model()


class SubscriptionPlanViewSet(viewsets.ReadOnlyModelViewSet):
    """
    A viewset for viewing subscription plans.
    """
    queryset = SubscriptionPlan.objects.filter(is_active=True)
    serializer_class = SubscriptionPlanSerializer
    permission_classes = [permissions.IsAuthenticated]

    def list(self, request, *args, **kwargs):
        """
        List all active subscription plans.
        Logs the access in the audit system.
        """
        # Log this access
        AuthAuditLog.objects.create(
            user=request.user,
            action='SUBSCRIPTION_PLANS_VIEW',
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT'),
            status='SUCCESS',
            details=None
        )
        
        return super().list(request, *args, **kwargs)


class UserSubscriptionView(views.APIView):
    """
    API view for retrieving the current user's subscription.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        """
        Get the current user's subscription information.
        If no subscription exists, returns a 404 response.
        """
        try:
            subscription = UserSubscription.objects.get(user=request.user)
            serializer = UserSubscriptionSerializer(subscription)
            
            # Log this access
            AuthAuditLog.objects.create(
                user=request.user,
                action='SUBSCRIPTION_VIEW',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='SUCCESS',
                details=None
            )
            
            return Response(serializer.data)
        except UserSubscription.DoesNotExist:
            # Log the failed access
            AuthAuditLog.objects.create(
                user=request.user,
                action='SUBSCRIPTION_VIEW',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': 'No active subscription found'}
            )
            
            return Response(
                {'error': 'You do not have an active subscription.'},
                status=status.HTTP_404_NOT_FOUND
            )


class SubscriptionHistoryView(generics.ListAPIView):
    """
    API view for listing a user's subscription history.
    """
    serializer_class = SubscriptionHistorySerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        """
        Return only the subscription history for the current user.
        """
        return SubscriptionHistory.objects.filter(
            user=self.request.user
        ).select_related('from_plan', 'to_plan').order_by('-timestamp')
    
    def list(self, request, *args, **kwargs):
        """
        List subscription history with audit logging.
        """
        # Log this access
        AuthAuditLog.objects.create(
            user=request.user,
            action='SUBSCRIPTION_HISTORY_VIEW',
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT'),
            status='SUCCESS',
            details=None
        )
        
        return super().list(request, *args, **kwargs)


class CreditPackageViewSet(viewsets.ReadOnlyModelViewSet):
    """
    A viewset for viewing credit packages available for purchase.
    """
    queryset = CreditPackage.objects.filter(is_active=True)
    serializer_class = CreditPackageSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def list(self, request, *args, **kwargs):
        """
        List credit packages with audit logging.
        """
        # Check if user is allowed to purchase additional credits
        try:
            subscription = UserSubscription.objects.get(user=request.user)
            if not subscription.plan.can_purchase_additional_credits:
                # Log this access
                AuthAuditLog.objects.create(
                    user=request.user,
                    action='CREDIT_PACKAGES_VIEW',
                    ip_address=request.META.get('REMOTE_ADDR'),
                    user_agent=request.META.get('HTTP_USER_AGENT'),
                    status='FAILED',
                    details={'error': 'User plan does not allow additional credit purchases'}
                )
                
                return Response(
                    {'error': 'Your subscription plan does not allow additional credit purchases.'},
                    status=status.HTTP_403_FORBIDDEN
                )
        except UserSubscription.DoesNotExist:
            # Log this access
            AuthAuditLog.objects.create(
                user=request.user,
                action='CREDIT_PACKAGES_VIEW',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': 'No active subscription found'}
            )
            
            return Response(
                {'error': 'You need an active subscription to purchase additional credits.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Log successful access
        AuthAuditLog.objects.create(
            user=request.user,
            action='CREDIT_PACKAGES_VIEW',
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT'),
            status='SUCCESS',
            details=None
        )
        
        return super().list(request, *args, **kwargs)


class CreditPurchaseView(views.APIView):
    """
    API view for initiating a credit package purchase.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        """
        Initiate a purchase of additional credits.
        This endpoint will create a pending purchase record and
        return a checkout session URL for Stripe payment.
        """
        serializer = CreateCreditPurchaseSerializer(data=request.data)
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        # Check if user can purchase additional credits
        try:
            subscription = UserSubscription.objects.get(user=request.user)
            if not subscription.plan.can_purchase_additional_credits:
                # Log this access
                AuthAuditLog.objects.create(
                    user=request.user,
                    action='CREDIT_PURCHASE_INITIATE',
                    ip_address=request.META.get('REMOTE_ADDR'),
                    user_agent=request.META.get('HTTP_USER_AGENT'),
                    status='FAILED',
                    details={'error': 'User plan does not allow additional credit purchases'}
                )
                
                return Response(
                    {'error': 'Your subscription plan does not allow additional credit purchases.'},
                    status=status.HTTP_403_FORBIDDEN
                )
        except UserSubscription.DoesNotExist:
            # Log this access
            AuthAuditLog.objects.create(
                user=request.user,
                action='CREDIT_PURCHASE_INITIATE',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': 'No active subscription found'}
            )
            
            return Response(
                {'error': 'You need an active subscription to purchase additional credits.'},
                status=status.HTTP_403_FORBIDDEN
            )
        
        # Get the credit package
        package_id = serializer.validated_data['package_id']
        package = get_object_or_404(CreditPackage, id=package_id, is_active=True)
        
        # Create a pending purchase record
        purchase = CreditPurchase.objects.create(
            user=request.user,
            package=package,
            credits=package.credits,
            amount_paid=package.price,
            currency=package.currency,
            status='pending',
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT')
        )
        
        try:
            # Get success and cancel URLs from serializer if provided, otherwise use defaults
            success_url = serializer.validated_data.get('success_url')
            cancel_url = serializer.validated_data.get('cancel_url')
            
            # If URLs are not provided, construct default ones
            if not success_url:
                success_url = request.build_absolute_uri(f'/api/v1/subscriptions/credits/purchase/success/{purchase.id}/')
            if not cancel_url:
                cancel_url = request.build_absolute_uri('/account/credits')
            
            # Create a checkout session using the StripePaymentService
            if DEVELOPMENT_MODE and settings.DEBUG:
                # In development mode, create a "fake" payment directly
                payment_data = StripePaymentService.create_development_mode_payment(
                    request.user, package
                )
                
                # Update the purchase with payment data
                purchase.payment_intent_id = payment_data['payment_intent_id']
                purchase.payment_method = payment_data['payment_method']
                purchase.status = 'completed'
                purchase.completed_at = timezone.now()
                purchase.save()
                
                # Allocate the credits to the user's balance
                from credits.services import CreditService
                CreditService.allocate_purchased_credits(
                    user=request.user,
                    amount=package.credits,
                    purchase=purchase,
                    description=f"Purchase of {package.credits} credits for ${package.price}"
                )
                
                # Update the user's subscription with the purchased credits
                subscription.purchased_credits += package.credits
                subscription.save()
                
                # Log the successful purchase
                AuthAuditLog.objects.create(
                    user=request.user,
                    action='CREDIT_PURCHASE_COMPLETED',
                    ip_address=request.META.get('REMOTE_ADDR'),
                    user_agent=request.META.get('HTTP_USER_AGENT'),
                    status='SUCCESS',
                    details={
                        'purchase_id': str(purchase.id),
                        'package_id': str(package.id),
                        'credits': package.credits,
                        'mode': 'development'
                    }
                )
                
                # Return success response with redirect to success URL
                return Response({
                    'success': True,
                    'mode': 'development',
                    'redirect_url': success_url,
                    'purchase_id': str(purchase.id),
                    'message': f'Successfully purchased {package.credits} credits in development mode'
                })
            else:
                # In production mode, create a real Stripe checkout session
                checkout_session = StripePaymentService.create_checkout_session(
                    request.user, package, success_url, cancel_url
                )
                
                # Log successful initiation
                AuthAuditLog.objects.create(
                    user=request.user,
                    action='CREDIT_PURCHASE_INITIATE',
                    ip_address=request.META.get('REMOTE_ADDR'),
                    user_agent=request.META.get('HTTP_USER_AGENT'),
                    status='SUCCESS',
                    details={
                        'purchase_id': str(purchase.id),
                        'package_id': str(package.id),
                        'session_id': checkout_session['session_id']
                    }
                )
                
                # Return the checkout session URL
                return Response({
                    'success': True,
                    'checkout_url': checkout_session['checkout_url'],
                    'session_id': checkout_session['session_id'],
                    'purchase_id': str(purchase.id)
                })
        except stripe.error.StripeError as e:
            # Log the failure
            AuthAuditLog.objects.create(
                user=request.user,
                action='CREDIT_PURCHASE_INITIATE',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': str(e), 'package_id': str(package.id)}
            )
            
            # Update the purchase status
            purchase.status = 'failed'
            purchase.save()
            
            return Response({
                'error': f'Failed to create checkout session: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        except Exception as e:
            # Log the failure
            AuthAuditLog.objects.create(
                user=request.user,
                action='CREDIT_PURCHASE_INITIATE',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': str(e), 'package_id': str(package.id)}
            )
            
            # Update the purchase status
            purchase.status = 'failed'
            purchase.save()
            
            return Response({
                'error': f'Failed to create checkout session: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class CreditPurchaseHistoryView(generics.ListAPIView):
    """
    API view for listing a user's credit purchase history.
    """
    serializer_class = CreditPurchaseSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_queryset(self):
        """
        Return only the credit purchases for the current user.
        """
        return CreditPurchase.objects.filter(
            user=self.request.user
        ).select_related('package').order_by('-purchased_at')
    
    def list(self, request, *args, **kwargs):
        """
        List purchase history with audit logging.
        """
        # Log this access
        AuthAuditLog.objects.create(
            user=request.user,
            action='CREDIT_PURCHASE_HISTORY_VIEW',
            ip_address=request.META.get('REMOTE_ADDR'),
            user_agent=request.META.get('HTTP_USER_AGENT'),
            status='SUCCESS',
            details=None
        )
        
        return super().list(request, *args, **kwargs)


class ChangePlanView(views.APIView):
    """
    API view for changing a user's subscription plan.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        """
        Request a subscription plan change.
        This will initiate a Stripe checkout session for the plan upgrade/downgrade.
        """
        serializer = ChangePlanSerializer(data=request.data, context={'request': request})
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        # Get validated data
        current_subscription = serializer.validated_data['current_subscription']
        new_plan = serializer.validated_data['new_plan']
        
        # In a real implementation, this would initialize a Stripe checkout session
        # for subscription update. For now, we'll directly update the subscription.
        
        # Process the plan change
        try:
            # Use the service function to handle the plan change
            updated_subscription = change_subscription_plan(current_subscription, new_plan)
            
            # Log the plan change
            AuthAuditLog.objects.create(
                user=request.user,
                action='SUBSCRIPTION_PLAN_CHANGE',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='SUCCESS',
                details={
                    'old_plan_id': str(current_subscription.plan.id),
                    'old_plan_name': current_subscription.plan.name,
                    'new_plan_id': str(new_plan.id),
                    'new_plan_name': new_plan.name
                }
            )
            
            # Return the updated subscription
            return Response({
                'message': f'Subscription plan changed successfully to {new_plan.name}.',
                'subscription': UserSubscriptionSerializer(updated_subscription).data
            })
            
        except Exception as e:
            # Log the failure
            AuthAuditLog.objects.create(
                user=request.user,
                action='SUBSCRIPTION_PLAN_CHANGE',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={
                    'error': str(e),
                    'old_plan_id': str(current_subscription.plan.id),
                    'new_plan_id': str(new_plan.id)
                }
            )
            
            return Response({
                'error': f'Failed to change subscription plan: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class CancelSubscriptionView(views.APIView):
    """
    API view for canceling a user's subscription.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        """
        Cancel the user's current subscription.
        """
        serializer = CancelSubscriptionSerializer(data=request.data, context={'request': request})
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        # Get validated data
        subscription = serializer.validated_data['subscription']
        
        # In a real implementation, this would cancel the subscription in Stripe.
        # For now, we'll directly cancel the subscription in our database.
        
        try:
            # Use the service function to handle the cancellation
            canceled_subscription = cancel_subscription(subscription)
            
            # Log the cancellation
            AuthAuditLog.objects.create(
                user=request.user,
                action='SUBSCRIPTION_CANCEL',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='SUCCESS',
                details={
                    'plan_id': str(subscription.plan.id),
                    'plan_name': subscription.plan.name,
                    'canceled_at': timezone.now().isoformat()
                }
            )
            
            return Response({
                'message': 'Subscription canceled successfully.',
                'subscription': UserSubscriptionSerializer(canceled_subscription).data
            })
            
        except Exception as e:
            # Log the failure
            AuthAuditLog.objects.create(
                user=request.user,
                action='SUBSCRIPTION_CANCEL',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': str(e)}
            )
            
            return Response({
                'error': f'Failed to cancel subscription: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class ReactivateSubscriptionView(views.APIView):
    """
    API view for reactivating a canceled subscription.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        """
        Reactivate a previously canceled subscription.
        """
        serializer = ReactivateSubscriptionSerializer(data=request.data, context={'request': request})
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        # Get validated data
        subscription = serializer.validated_data['subscription']
        
        # In a real implementation, this would reactivate the subscription in Stripe.
        # For now, we'll directly reactivate the subscription in our database.
        
        try:
            # Use the service function to handle the reactivation
            reactivated_subscription = reactivate_subscription(subscription)
            
            # Log the reactivation
            AuthAuditLog.objects.create(
                user=request.user,
                action='SUBSCRIPTION_REACTIVATE',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='SUCCESS',
                details={
                    'plan_id': str(subscription.plan.id),
                    'plan_name': subscription.plan.name,
                    'reactivated_at': timezone.now().isoformat()
                }
            )
            
            return Response({
                'message': 'Subscription reactivated successfully.',
                'subscription': UserSubscriptionSerializer(reactivated_subscription).data
            })
            
        except Exception as e:
            # Log the failure
            AuthAuditLog.objects.create(
                user=request.user,
                action='SUBSCRIPTION_REACTIVATE',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': str(e)}
            )
            
            return Response({
                'error': f'Failed to reactivate subscription: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class SubscriptionCheckoutView(views.APIView):
    """
    API view for creating a subscription checkout session.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        """
        Create a Stripe checkout session for a new subscription.
        """
        serializer = CreateSubscriptionCheckoutSerializer(data=request.data, context={'request': request})
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        # Get validated data
        plan = serializer.validated_data['plan']
        success_url = serializer.validated_data['success_url']
        cancel_url = serializer.validated_data['cancel_url']
        
        try:
            # Create a checkout session
            if DEVELOPMENT_MODE and settings.DEBUG:
                # In development mode, create a "fake" subscription directly
                subscription_data = StripeSubscriptionService.create_development_mode_subscription(
                    request.user, plan.plan_type
                )
                
                # Return success response with redirect to success URL
                return Response({
                    'success': True,
                    'mode': 'development',
                    'redirect_url': success_url,
                    'subscription_data': subscription_data
                })
            else:
                # In production mode, create a real Stripe checkout session
                checkout_session = StripeSubscriptionService.create_checkout_session(
                    request.user, plan.plan_type.lower(), success_url, cancel_url
                )
                
                # Log the checkout session creation
                AuthAuditLog.objects.create(
                    user=request.user,
                    action='SUBSCRIPTION_CHECKOUT_CREATED',
                    ip_address=request.META.get('REMOTE_ADDR'),
                    user_agent=request.META.get('HTTP_USER_AGENT'),
                    status='SUCCESS',
                    details={
                        'session_id': checkout_session['session_id'],
                        'plan_id': str(plan.id),
                        'plan_name': plan.name,
                        'plan_type': plan.plan_type
                    }
                )
                
                # Return the checkout session URL
                return Response({
                    'success': True,
                    'checkout_url': checkout_session['checkout_url'],
                    'session_id': checkout_session['session_id']
                })
                
        except stripe.error.StripeError as e:
            # Log the failure
            AuthAuditLog.objects.create(
                user=request.user,
                action='SUBSCRIPTION_CHECKOUT_CREATED',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': str(e), 'plan_id': str(plan.id)}
            )
            
            return Response({
                'error': f'Failed to create checkout session: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        except Exception as e:
            # Log the failure
            AuthAuditLog.objects.create(
                user=request.user,
                action='SUBSCRIPTION_CHECKOUT_CREATED',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': str(e), 'plan_id': str(plan.id)}
            )
            
            return Response({
                'error': f'Failed to create checkout session: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class SubscriptionCustomerPortalView(views.APIView):
    """
    API view for creating a Stripe Customer Portal session.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        """
        Create a Stripe Customer Portal session.
        """
        serializer = CustomerPortalSessionSerializer(data=request.data, context={'request': request})
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        # Get validated data
        return_url = serializer.validated_data['return_url']
        
        try:
            # Create a customer portal session
            if DEVELOPMENT_MODE and settings.DEBUG:
                # In development mode, just return a fake portal URL
                return Response({
                    'success': True,
                    'mode': 'development',
                    'portal_url': return_url,
                    'message': 'Development mode: Redirecting back to return URL'
                })
            else:
                # In production mode, create a real Stripe Customer Portal session
                portal_session = StripeSubscriptionService.create_customer_portal_session(
                    request.user, return_url
                )
                
                # Log the portal session creation
                AuthAuditLog.objects.create(
                    user=request.user,
                    action='CUSTOMER_PORTAL_SESSION_CREATED',
                    ip_address=request.META.get('REMOTE_ADDR'),
                    user_agent=request.META.get('HTTP_USER_AGENT'),
                    status='SUCCESS',
                    details={
                        'session_id': portal_session['session_id']
                    }
                )
                
                # Return the portal session URL
                return Response({
                    'success': True,
                    'portal_url': portal_session['portal_url']
                })
                
        except stripe.error.StripeError as e:
            # Log the failure
            AuthAuditLog.objects.create(
                user=request.user,
                action='CUSTOMER_PORTAL_SESSION_CREATED',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': str(e)}
            )
            
            return Response({
                'error': f'Failed to create customer portal session: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        except Exception as e:
            # Log the failure
            AuthAuditLog.objects.create(
                user=request.user,
                action='CUSTOMER_PORTAL_SESSION_CREATED',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': str(e)}
            )
            
            return Response({
                'error': f'Failed to create customer portal session: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class SubscriptionCheckoutSuccessView(views.APIView):
    """
    API view for handling successful subscription checkout completion.
    This is used in development mode as an alternative to webhooks.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request, session_id=None):
        """
        Handle a successful checkout, creating the subscription in our database.
        In production, this would be handled by webhooks, but this provides a
        development-friendly alternative.
        """
        if not DEVELOPMENT_MODE:
            return Response({
                'error': 'This endpoint is only available in development mode'
            }, status=status.HTTP_403_FORBIDDEN)
        
        # Get session ID from URL params or body
        if not session_id:
            session_id = request.query_params.get('session_id')
            
        if not session_id:
            return Response({
                'error': 'Missing session_id parameter'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            from .services import create_subscription
            from django.contrib.auth import get_user_model
            User = get_user_model()
            
            # In development mode, the session ID might be a fake one
            if session_id.startswith('dev_'):
                # Parse the plan type and user ID from the fake session ID
                # Expected format: dev_<plan_type>_<user_id>
                parts = session_id.split('_')
                if len(parts) != 3:
                    raise ValueError(f"Invalid development mode session ID format: {session_id}")
                
                plan_type = parts[1].capitalize()
                user_id = parts[2]
                
                # Get the user and plan
                user = User.objects.get(id=user_id)
                plan = SubscriptionPlan.objects.get(plan_type=plan_type, is_active=True)
                
                # Create the subscription
                subscription = create_subscription(user, plan)
                
                # Log the subscription creation
                AuthAuditLog.objects.create(
                    user=user,
                    action='SUBSCRIPTION_CREATED',
                    ip_address=request.META.get('REMOTE_ADDR'),
                    user_agent=request.META.get('HTTP_USER_AGENT'),
                    status='SUCCESS',
                    details={
                        'plan_id': str(plan.id),
                        'plan_name': plan.name,
                        'plan_type': plan.plan_type,
                        'session_id': session_id,
                        'mode': 'development'
                    }
                )
                
                return Response({
                    'success': True,
                    'mode': 'development',
                    'message': f'Successfully created {plan_type} subscription for user {user.email}',
                    'subscription': UserSubscriptionSerializer(subscription).data
                })
            else:
                # For real session IDs, process the checkout session
                subscription_data = StripeSubscriptionService.handle_checkout_session_completed(session_id)
                
                # Get the user and plan
                user = User.objects.get(id=subscription_data['user_id'])
                plan = SubscriptionPlan.objects.get(plan_type=subscription_data['plan_type'], is_active=True)
                
                # Create the subscription
                subscription = create_subscription(
                    user, 
                    plan, 
                    stripe_subscription_id=subscription_data.get('stripe_subscription_id'),
                    stripe_customer_id=subscription_data.get('stripe_customer_id')
                )
                
                # Log the subscription creation
                AuthAuditLog.objects.create(
                    user=user,
                    action='SUBSCRIPTION_CREATED',
                    ip_address=request.META.get('REMOTE_ADDR'),
                    user_agent=request.META.get('HTTP_USER_AGENT'),
                    status='SUCCESS',
                    details={
                        'plan_id': str(plan.id),
                        'plan_name': plan.name,
                        'plan_type': plan.plan_type,
                        'session_id': session_id,
                        'stripe_subscription_id': subscription_data.get('stripe_subscription_id')
                    }
                )
                
                return Response({
                    'success': True,
                    'message': f'Successfully created {plan.plan_type} subscription for user {user.email}',
                    'subscription': UserSubscriptionSerializer(subscription).data
                })
                
        except stripe.error.StripeError as e:
            # Log the failure
            AuthAuditLog.objects.create(
                user=request.user,
                action='SUBSCRIPTION_CHECKOUT_SUCCESS',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': str(e), 'session_id': session_id}
            )
            
            return Response({
                'error': f'Failed to process checkout success: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        except Exception as e:
            # Log the failure
            AuthAuditLog.objects.create(
                user=request.user,
                action='SUBSCRIPTION_CHECKOUT_SUCCESS',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': str(e), 'session_id': session_id}
            )
            
            return Response({
                'error': f'Failed to process checkout success: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class CreditPurchaseSuccessView(views.APIView):
    """
    API view for handling successful one-time payment completion.
    This is used in development mode as an alternative to webhooks.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request, purchase_id=None, session_id=None):
        """
        Handle a successful payment, updating the purchase status and allocating credits.
        In production, this would be handled by webhooks, but this provides a
        development-friendly alternative.
        """
        if not DEVELOPMENT_MODE:
            return Response({
                'error': 'This endpoint is only available in development mode'
            }, status=status.HTTP_403_FORBIDDEN)
        
        # Get purchase ID from URL params or body
        if not purchase_id:
            purchase_id = request.query_params.get('purchase_id')
            
        if not purchase_id:
            return Response({
                'error': 'Missing purchase_id parameter'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            # Get the purchase
            purchase = get_object_or_404(CreditPurchase, id=purchase_id)
            
            # Verify that the purchase belongs to the authenticated user
            if purchase.user != request.user:
                return Response({
                    'error': 'This purchase does not belong to you'
                }, status=status.HTTP_403_FORBIDDEN)
            
            # Check if the purchase is already completed
            if purchase.status == 'completed':
                return Response({
                    'success': True,
                    'message': 'This purchase has already been processed',
                    'purchase': CreditPurchaseSerializer(purchase).data
                })
                
            # Process the payment
            if session_id:  # For real Stripe sessions
                # Retrieve payment data from Stripe
                payment_data = StripePaymentService.handle_checkout_session_completed(session_id)
                
                # Update the purchase with payment data
                purchase.payment_intent_id = payment_data['payment_intent_id']
                purchase.payment_method = payment_data['payment_method']
                purchase.receipt_url = payment_data['receipt_url']
                purchase.status = 'completed'
                purchase.completed_at = timezone.now()
                purchase.save()
            else:  # For development mode or when session_id isn't provided
                # Update the purchase status directly
                purchase.status = 'completed'
                purchase.completed_at = timezone.now()
                purchase.save()
            
            # Allocate the credits to the user's balance
            from credits.services import CreditService
            CreditService.allocate_purchased_credits(
                user=purchase.user,
                amount=purchase.credits,
                purchase=purchase,
                description=f"Purchase of {purchase.credits} credits for ${purchase.amount_paid} {purchase.currency}"
            )
            
            # Update the user's subscription with the purchased credits
            try:
                subscription = UserSubscription.objects.get(user=purchase.user)
                subscription.purchased_credits += purchase.credits
                subscription.save()
            except UserSubscription.DoesNotExist:
                # Should not happen due to prior validation, but handle just in case
                pass
            
            # Log the successful purchase
            AuthAuditLog.objects.create(
                user=purchase.user,
                action='CREDIT_PURCHASE_COMPLETED',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='SUCCESS',
                details={
                    'purchase_id': str(purchase.id),
                    'package_id': str(purchase.package.id),
                    'credits': purchase.credits,
                    'mode': 'development' if not session_id else 'production',
                    'session_id': session_id
                }
            )
            
            return Response({
                'success': True,
                'message': f'Successfully purchased {purchase.credits} credits',
                'purchase': CreditPurchaseSerializer(purchase).data
            })
                
        except stripe.error.StripeError as e:
            # Log the failure
            AuthAuditLog.objects.create(
                user=request.user,
                action='CREDIT_PURCHASE_COMPLETION',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': str(e), 'purchase_id': purchase_id, 'session_id': session_id}
            )
            
            return Response({
                'error': f'Failed to process credit purchase: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        except Exception as e:
            # Log the failure
            AuthAuditLog.objects.create(
                user=request.user,
                action='CREDIT_PURCHASE_COMPLETION',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': str(e), 'purchase_id': purchase_id}
            )
            
            return Response({
                'error': f'Failed to process credit purchase: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class StripeWebhookView(views.APIView):
    """
    API view for handling Stripe webhook events.
    This endpoint receives webhook events from Stripe and processes them accordingly.
    """
    permission_classes = []  # No authentication required for webhooks
    
    def post(self, request):
        """
        Process a webhook event from Stripe.
        """
        from . import webhooks
        
        payload = request.body
        sig_header = request.META.get('HTTP_STRIPE_SIGNATURE')
        webhook_secret = settings.STRIPE_WEBHOOK_SECRET
        
        if not sig_header:
            return Response({
                'error': 'Missing Stripe signature header'
            }, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            # Verify the event signature
            event = stripe.Webhook.construct_event(
                payload, sig_header, webhook_secret
            )
            
            # Check for idempotency - skip processing if event was already handled
            event_id = event['id']
            if webhooks.is_event_processed(event_id):
                logger.info(f"Skipping already processed webhook event {event_id}")
                return Response({'status': 'success', 'message': 'Event already processed'})
            
            # Get the event type
            event_type = event['type']
            
            # Get the appropriate handler
            handler = webhooks.get_event_handler(event_type)
            
            if handler:
                # Process the event with the handler
                result = handler(event, request)
                
                # Mark the event as processed
                webhooks.mark_event_processed(event_id)
                
                # Log successful processing
                logger.info(f"Successfully processed webhook event {event_id} of type {event_type}")
                
                # Return the result
                return Response({'status': 'success', 'result': result})
            else:
                # Unhandled event type
                logger.warning(f"Unhandled webhook event type: {event_type}")
                return Response({'status': 'unhandled', 'message': f'Event type {event_type} not supported'})
            
        except stripe.error.SignatureVerificationError as e:
            # Log the failure
            AuthAuditLog.objects.create(
                user=None,
                action='STRIPE_WEBHOOK',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': f'Signature verification failed: {str(e)}'}
            )
            
            return Response({
                'error': f'Signature verification failed: {str(e)}'
            }, status=status.HTTP_400_BAD_REQUEST)
        except Exception as e:
            # Log the failure
            AuthAuditLog.objects.create(
                user=None,
                action='STRIPE_WEBHOOK',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': str(e)}
            )
            
            logger.error(f"Error processing webhook: {str(e)}", exc_info=True)
            
            return Response({
                'error': f'Failed to process webhook: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


class SubscriptionCustomerPortalView(views.APIView):
    """
    API view for creating a Stripe Customer Portal session.
    """
    permission_classes = [permissions.IsAuthenticated]
    
    def post(self, request):
        """
        Create a Stripe Customer Portal session.
        """
        serializer = CustomerPortalSessionSerializer(data=request.data, context={'request': request})
        if not serializer.is_valid():
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
        # Get validated data
        return_url = serializer.validated_data['return_url']
        
        try:
            # Create a customer portal session
            if DEVELOPMENT_MODE and settings.DEBUG:
                # In development mode, just return a fake portal URL
                return Response({
                    'success': True,
                    'mode': 'development',
                    'portal_url': return_url,
                    'message': 'Development mode: Redirecting back to return URL'
                })
            else:
                # In production mode, create a real Stripe Customer Portal session
                portal_session = StripeSubscriptionService.create_customer_portal_session(
                    request.user, return_url
                )
                
                # Log the portal session creation
                AuthAuditLog.objects.create(
                    user=request.user,
                    action='CUSTOMER_PORTAL_SESSION_CREATED',
                    ip_address=request.META.get('REMOTE_ADDR'),
                    user_agent=request.META.get('HTTP_USER_AGENT'),
                    status='SUCCESS',
                    details={
                        'session_id': portal_session['session_id']
                    }
                )
                
                # Return the portal session URL
                return Response({
                    'success': True,
                    'portal_url': portal_session['portal_url']
                })
                
        except stripe.error.StripeError as e:
            # Log the failure
            AuthAuditLog.objects.create(
                user=request.user,
                action='CUSTOMER_PORTAL_SESSION_CREATED',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': str(e)}
            )
            
            return Response({
                'error': f'Failed to create customer portal session: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
        except Exception as e:
            # Log the failure
            AuthAuditLog.objects.create(
                user=request.user,
                action='CUSTOMER_PORTAL_SESSION_CREATED',
                ip_address=request.META.get('REMOTE_ADDR'),
                user_agent=request.META.get('HTTP_USER_AGENT'),
                status='FAILED',
                details={'error': str(e)}
            )
            
            return Response({
                'error': f'Failed to create customer portal session: {str(e)}'
            }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)