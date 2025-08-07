# Generated manually to fix resume_text NULL constraint issue
# This migration allows resume_text to be NULL for Essential Analysis workflow

from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('analysis', '0002_rename_analysis_re_user_id_c6cc57_idx_analysis_re_user_id_a8d9c5_idx_and_more'),
    ]

    operations = [
        migrations.AlterField(
            model_name='analysisrequest',
            name='resume_text',
            field=models.TextField(blank=True, null=True),
        ),
    ]