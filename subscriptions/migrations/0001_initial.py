# Generated manually
import uuid
from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone
from django.core.validators import MinValueValidator


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
    ]

    operations = [
        migrations.CreateModel(
            name='CreditPackage',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('name', models.CharField(max_length=100)),
                ('description', models.TextField(blank=True)),
                ('credits', models.PositiveIntegerField(validators=[MinValueValidator(1)])),
                ('price', models.DecimalField(decimal_places=2, max_digits=10)),
                ('currency', models.CharField(default='USD', max_length=3)),
                ('stripe_product_id', models.CharField(blank=True, max_length=100, null=True)),
                ('stripe_price_id', models.CharField(blank=True, max_length=100, null=True)),
                ('is_active', models.BooleanField(default=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'db_table': 'credit_packages',
                'indexes': [models.Index(fields=['is_active'], name='credit_pack_is_acti_e7e8e1_idx')],
            },
        ),
        migrations.CreateModel(
            name='SubscriptionPlan',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('name', models.CharField(max_length=100)),
                ('plan_type', models.CharField(choices=[('Candidate', 'Candidate'), ('Employer', 'Employer'), ('Premium', 'Premium')], max_length=20)),
                ('description', models.TextField(blank=True)),
                ('price', models.DecimalField(decimal_places=2, max_digits=10)),
                ('currency', models.CharField(default='USD', max_length=3)),
                ('billing_cycle', models.CharField(choices=[('monthly', 'Monthly'), ('annual', 'Annual')], default='monthly', max_length=20)),
                ('monthly_credits', models.PositiveIntegerField(default=0)),
                ('can_access_candidate_analysis', models.BooleanField(default=False)),
                ('can_access_employer_analysis', models.BooleanField(default=False)),
                ('can_purchase_additional_credits', models.BooleanField(default=False)),
                ('stripe_product_id', models.CharField(blank=True, max_length=100, null=True)),
                ('stripe_price_id', models.CharField(blank=True, max_length=100, null=True)),
                ('is_active', models.BooleanField(default=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'db_table': 'subscription_plans',
                'indexes': [
                    models.Index(fields=['plan_type'], name='subscriptio_plan_ty_f9a511_idx'),
                    models.Index(fields=['is_active'], name='subscriptio_is_acti_b7348a_idx'),
                ],
            },
        ),
        migrations.CreateModel(
            name='UserSubscription',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('status', models.CharField(choices=[('Active', 'Active'), ('Past Due', 'Past Due'), ('Canceled', 'Canceled'), ('Unpaid', 'Unpaid')], default='Active', max_length=20)),
                ('current_period_credits', models.PositiveIntegerField(default=0)),
                ('current_period_credits_used', models.PositiveIntegerField(default=0)),
                ('purchased_credits', models.PositiveIntegerField(default=0)),
                ('purchased_credits_used', models.PositiveIntegerField(default=0)),
                ('start_date', models.DateTimeField(default=django.utils.timezone.now)),
                ('current_period_start', models.DateTimeField(default=django.utils.timezone.now)),
                ('current_period_end', models.DateTimeField(blank=True, null=True)),
                ('canceled_at', models.DateTimeField(blank=True, null=True)),
                ('ended_at', models.DateTimeField(blank=True, null=True)),
                ('stripe_subscription_id', models.CharField(blank=True, max_length=100, null=True)),
                ('stripe_customer_id', models.CharField(blank=True, max_length=100, null=True)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('plan', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='subscribers', to='subscriptions.subscriptionplan')),
                ('user', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='subscription', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'db_table': 'user_subscriptions',
                'indexes': [
                    models.Index(fields=['user'], name='user_subscr_user_id_a7d2bc_idx'),
                    models.Index(fields=['status'], name='user_subscr_status_ef71f3_idx'),
                    models.Index(fields=['current_period_end'], name='user_subscr_current_7b8f96_idx'),
                    models.Index(fields=['stripe_subscription_id'], name='user_subscr_stripe__1c01c0_idx'),
                ],
            },
        ),
        migrations.CreateModel(
            name='CreditPurchase',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('credits', models.PositiveIntegerField()),
                ('amount_paid', models.DecimalField(decimal_places=2, max_digits=10)),
                ('currency', models.CharField(default='USD', max_length=3)),
                ('status', models.CharField(choices=[('pending', 'Pending'), ('completed', 'Completed'), ('failed', 'Failed'), ('refunded', 'Refunded')], default='pending', max_length=20)),
                ('payment_intent_id', models.CharField(blank=True, max_length=100, null=True)),
                ('payment_method', models.CharField(blank=True, max_length=100, null=True)),
                ('receipt_url', models.URLField(blank=True, max_length=500, null=True)),
                ('purchased_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('completed_at', models.DateTimeField(blank=True, null=True)),
                ('ip_address', models.GenericIPAddressField(blank=True, null=True)),
                ('user_agent', models.TextField(blank=True, null=True)),
                ('package', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='purchases', to='subscriptions.creditpackage')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='credit_purchases', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'db_table': 'credit_purchases',
                'ordering': ['-purchased_at'],
                'indexes': [
                    models.Index(fields=['user'], name='credit_purc_user_id_a52a01_idx'),
                    models.Index(fields=['status'], name='credit_purc_status_8af3ca_idx'),
                    models.Index(fields=['purchased_at'], name='credit_purc_purchas_9da5cf_idx'),
                    models.Index(fields=['payment_intent_id'], name='credit_purc_payment_25f9f5_idx'),
                ],
            },
        ),
        migrations.CreateModel(
            name='SubscriptionHistory',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('timestamp', models.DateTimeField(default=django.utils.timezone.now)),
                ('action', models.CharField(choices=[('created', 'Subscription Created'), ('renewed', 'Subscription Renewed'), ('changed', 'Plan Changed'), ('canceled', 'Subscription Canceled'), ('reactivated', 'Subscription Reactivated'), ('payment_failed', 'Payment Failed'), ('payment_succeeded', 'Payment Succeeded'), ('credits_added', 'Credits Added'), ('credits_reset', 'Credits Reset'), ('status_changed', 'Status Changed')], max_length=30)),
                ('from_status', models.CharField(blank=True, max_length=20, null=True)),
                ('to_status', models.CharField(blank=True, max_length=20, null=True)),
                ('credits_affected', models.IntegerField(blank=True, null=True)),
                ('details', models.JSONField(blank=True, null=True)),
                ('ip_address', models.GenericIPAddressField(blank=True, null=True)),
                ('user_agent', models.TextField(blank=True, null=True)),
                ('from_plan', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name='history_from', to='subscriptions.subscriptionplan')),
                ('subscription', models.ForeignKey(null=True, on_delete=django.db.models.deletion.CASCADE, related_name='history', to='subscriptions.usersubscription')),
                ('to_plan', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.PROTECT, related_name='history_to', to='subscriptions.subscriptionplan')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='subscription_history', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'db_table': 'subscription_history',
                'ordering': ['-timestamp'],
                'indexes': [
                    models.Index(fields=['user'], name='subscriptio_user_id_b4ce1d_idx'),
                    models.Index(fields=['subscription'], name='subscriptio_subscri_4a96f2_idx'),
                    models.Index(fields=['timestamp'], name='subscriptio_timesta_7bb6b3_idx'),
                    models.Index(fields=['action'], name='subscriptio_action_a8c006_idx'),
                ],
            },
        ),
    ]