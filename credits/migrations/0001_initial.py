# Generated manually
from django.conf import settings
from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone
import uuid


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        migrations.swappable_dependency(settings.AUTH_USER_MODEL),
        ('subscriptions', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='CreditTransaction',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('transaction_type', models.CharField(choices=[('allocation', 'Credit Allocation'), ('reservation', 'Credit Reservation'), ('consumption', 'Credit Consumption'), ('refund', 'Credit Refund'), ('expiration', 'Credit Expiration'), ('adjustment', 'Manual Adjustment')], max_length=20)),
                ('credit_source', models.CharField(choices=[('subscription', 'Subscription Credits'), ('purchased', 'Purchased Credits'), ('mixed', 'Mixed Sources')], max_length=20)),
                ('amount', models.IntegerField()),
                ('description', models.CharField(max_length=255)),
                ('status', models.CharField(choices=[('pending', 'Pending'), ('completed', 'Completed'), ('failed', 'Failed'), ('canceled', 'Canceled')], default='completed', max_length=20)),
                ('reference_id', models.UUIDField(blank=True, null=True)),
                ('created_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('details', models.JSONField(blank=True, null=True)),
                ('subscription', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='credit_transactions', to='subscriptions.usersubscription')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='credit_transactions', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'db_table': 'credit_transactions',
                'ordering': ['-created_at'],
                'indexes': [models.Index(fields=['user'], name='credit_tran_user_id_0fd8ec_idx'), models.Index(fields=['subscription'], name='credit_tran_subscri_bdf52d_idx'), models.Index(fields=['transaction_type'], name='credit_tran_transac_e02a98_idx'), models.Index(fields=['credit_source'], name='credit_tran_credit__3599c9_idx'), models.Index(fields=['created_at'], name='credit_tran_created_0f2e7c_idx'), models.Index(fields=['reference_id'], name='credit_tran_referen_c56fa8_idx'), models.Index(fields=['status'], name='credit_tran_status_f3ba42_idx')],
            },
        ),
        migrations.CreateModel(
            name='CreditBalance',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('subscription_credits_total', models.PositiveIntegerField(default=0)),
                ('subscription_credits_used', models.PositiveIntegerField(default=0)),
                ('subscription_credits_reserved', models.PositiveIntegerField(default=0)),
                ('purchased_credits_total', models.PositiveIntegerField(default=0)),
                ('purchased_credits_used', models.PositiveIntegerField(default=0)),
                ('purchased_credits_reserved', models.PositiveIntegerField(default=0)),
                ('last_updated', models.DateTimeField(auto_now=True)),
                ('subscription', models.OneToOneField(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='credit_balance', to='subscriptions.usersubscription')),
                ('user', models.OneToOneField(on_delete=django.db.models.deletion.CASCADE, related_name='credit_balance', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'db_table': 'credit_balances',
                'indexes': [models.Index(fields=['user'], name='credit_bala_user_id_f67a6f_idx'), models.Index(fields=['subscription'], name='credit_bala_subscri_9c2c2f_idx')],
            },
        ),
        migrations.CreateModel(
            name='CreditReservation',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('analysis_type', models.CharField(choices=[('essential', 'Essential Analysis'), ('deep', 'Deep Analysis')], max_length=20)),
                ('analysis_id', models.UUIDField(blank=True, null=True)),
                ('subscription_credits', models.PositiveIntegerField(default=0)),
                ('purchased_credits', models.PositiveIntegerField(default=0)),
                ('total_credits', models.PositiveIntegerField()),
                ('status', models.CharField(choices=[('active', 'Active'), ('completed', 'Completed'), ('refunded', 'Refunded'), ('expired', 'Expired'), ('failed', 'Failed')], default='active', max_length=20)),
                ('created_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('expires_at', models.DateTimeField()),
                ('completed_at', models.DateTimeField(blank=True, null=True)),
                ('subscription', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.CASCADE, related_name='credit_reservations', to='subscriptions.usersubscription')),
                ('transaction', models.ForeignKey(blank=True, null=True, on_delete=django.db.models.deletion.SET_NULL, related_name='reservations', to='credits.credittransaction')),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='credit_reservations', to=settings.AUTH_USER_MODEL)),
            ],
            options={
                'db_table': 'credit_reservations',
                'ordering': ['-created_at'],
                'indexes': [models.Index(fields=['user'], name='credit_rese_user_id_00d7a1_idx'), models.Index(fields=['subscription'], name='credit_rese_subscri_7b0cb2_idx'), models.Index(fields=['status'], name='credit_rese_status_e7ad31_idx'), models.Index(fields=['analysis_id'], name='credit_rese_analysi_03c3f7_idx'), models.Index(fields=['created_at'], name='credit_rese_created_2b27cc_idx'), models.Index(fields=['expires_at'], name='credit_rese_expires_e6222b_idx')],
            },
        ),
    ]