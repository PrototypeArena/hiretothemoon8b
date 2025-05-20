import os
from django.core.management.base import BaseCommand
from django.core.management import call_command
from django.conf import settings
from subscriptions.models import SubscriptionPlan, CreditPackage
from django.db import transaction


class Command(BaseCommand):
    help = 'Sets up subscription plans and credit packages from fixtures'

    def handle(self, *args, **options):
        try:
            # Check if plans already exist to avoid duplicates
            if SubscriptionPlan.objects.exists():
                self.stdout.write(self.style.WARNING(
                    'Subscription plans already exist in the database. '
                    'Use --force to override.'
                ))
                return

            # Load the fixtures
            with transaction.atomic():
                self.stdout.write(self.style.NOTICE('Loading subscription plans...'))
                call_command(
                    'loaddata',
                    'subscription_plans.json',
                    app_label='subscriptions'
                )
                
                self.stdout.write(self.style.NOTICE('Loading credit packages...'))
                call_command(
                    'loaddata',
                    'credit_packages.json',
                    app_label='subscriptions'
                )

            # Verify that the plans were loaded
            plan_count = SubscriptionPlan.objects.count()
            package_count = CreditPackage.objects.count()
            
            self.stdout.write(self.style.SUCCESS(
                f'Successfully loaded {plan_count} subscription plans and {package_count} credit packages.'
            ))
            
            # Verify Stripe product IDs match the settings
            self._verify_stripe_product_ids()
            
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error: {str(e)}'))
    
    def _verify_stripe_product_ids(self):
        """Verify that the Stripe product IDs in the database match the settings."""
        try:
            # Check subscription plans
            candidate_plan = SubscriptionPlan.objects.get(plan_type='Candidate')
            employer_plan = SubscriptionPlan.objects.get(plan_type='Employer')
            premium_plan = SubscriptionPlan.objects.get(plan_type='Premium')
            
            # Check credit packages
            small_package = CreditPackage.objects.get(credits=10)
            medium_package = CreditPackage.objects.get(credits=25)
            large_package = CreditPackage.objects.get(credits=50)
            
            # Verify against settings
            stripe_settings = settings.STRIPE_PRODUCTS
            
            errors = []
            
            # Subscription plans
            if candidate_plan.stripe_product_id != stripe_settings['subscription_plans']['candidate']['product_id']:
                errors.append('Candidate plan product ID mismatch')
            if candidate_plan.stripe_price_id != stripe_settings['subscription_plans']['candidate']['price_id']:
                errors.append('Candidate plan price ID mismatch')
                
            if employer_plan.stripe_product_id != stripe_settings['subscription_plans']['employer']['product_id']:
                errors.append('Employer plan product ID mismatch')
            if employer_plan.stripe_price_id != stripe_settings['subscription_plans']['employer']['price_id']:
                errors.append('Employer plan price ID mismatch')
                
            if premium_plan.stripe_product_id != stripe_settings['subscription_plans']['premium']['product_id']:
                errors.append('Premium plan product ID mismatch')
            if premium_plan.stripe_price_id != stripe_settings['subscription_plans']['premium']['price_id']:
                errors.append('Premium plan price ID mismatch')
            
            # Credit packages
            if small_package.stripe_product_id != stripe_settings['credit_packages']['small']['product_id']:
                errors.append('Small package product ID mismatch')
            if small_package.stripe_price_id != stripe_settings['credit_packages']['small']['price_id']:
                errors.append('Small package price ID mismatch')
                
            if medium_package.stripe_product_id != stripe_settings['credit_packages']['medium']['product_id']:
                errors.append('Medium package product ID mismatch')
            if medium_package.stripe_price_id != stripe_settings['credit_packages']['medium']['price_id']:
                errors.append('Medium package price ID mismatch')
                
            if large_package.stripe_product_id != stripe_settings['credit_packages']['large']['product_id']:
                errors.append('Large package product ID mismatch')
            if large_package.stripe_price_id != stripe_settings['credit_packages']['large']['price_id']:
                errors.append('Large package price ID mismatch')
            
            if errors:
                self.stdout.write(self.style.WARNING(
                    'Stripe product/price ID mismatches found: '
                    f'{", ".join(errors)}'
                ))
            else:
                self.stdout.write(self.style.SUCCESS(
                    'All Stripe product and price IDs match the settings.'
                ))
                
        except SubscriptionPlan.DoesNotExist:
            self.stdout.write(self.style.ERROR('One or more subscription plans not found.'))
        except CreditPackage.DoesNotExist:
            self.stdout.write(self.style.ERROR('One or more credit packages not found.'))
        except Exception as e:
            self.stdout.write(self.style.ERROR(f'Error verifying Stripe product IDs: {str(e)}'))