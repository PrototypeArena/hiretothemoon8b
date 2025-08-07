from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('authentication', '0002_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='authtoken',
            name='details',
            field=models.JSONField(blank=True, null=True),
        ),
        migrations.AlterField(
            model_name='authtoken',
            name='token_type',
            field=models.CharField(
                choices=[
                    ('Refresh', 'Refresh'),
                    ('Reset', 'Reset'),
                    ('EmailVerification', 'EmailVerification'),
                    ('EmailChange', 'EmailChange')
                ],
                max_length=20
            ),
        ),
        migrations.AddIndex(
            model_name='authtoken',
            index=models.Index(fields=['expires_at'], name='idx_token_expiration'),
        ),
        migrations.AddIndex(
            model_name='authtoken',
            index=models.Index(fields=['user', 'token_type', 'is_used'], name='idx_token_lookup'),
        ),
    ]