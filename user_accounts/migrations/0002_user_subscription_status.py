# Generated manually

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('user_accounts', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='user',
            name='subscription_status',
            field=models.CharField(
                choices=[
                    ('Active', 'Active'),
                    ('Past Due', 'Past Due'),
                    ('Canceled', 'Canceled'),
                    ('Unpaid', 'Unpaid')
                ],
                default='Active',
                max_length=20
            ),
        ),
    ]