import uuid
from django.db import migrations, models
import django.db.models.deletion
import django.utils.timezone


class Migration(migrations.Migration):

    initial = True

    dependencies = [
        ('auth', '0012_alter_user_first_name_max_length'),
        ('user_accounts', '0001_initial'),
    ]

    operations = [
        migrations.CreateModel(
            name='AnalysisType',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('name', models.CharField(max_length=50)),
                ('slug', models.SlugField(unique=True)),
                ('description', models.TextField()),
                ('component_type', models.CharField(choices=[('profile', 'Profile'), ('skills', 'Skills'), ('experience', 'Experience'), ('culture', 'Culture'), ('performance', 'Performance'), ('education', 'Education'), ('salary', 'Salary'), ('turnover', 'Turnover'), ('agility', 'Agility'), ('alignment', 'Alignment')], max_length=20)),
                ('analysis_level', models.CharField(choices=[('essential', 'Essential Analysis'), ('deep', 'Deep Analysis')], max_length=20)),
                ('perspective', models.CharField(choices=[('candidate', 'Candidate'), ('employer', 'Employer'), ('both', 'Both')], max_length=20)),
                ('is_active', models.BooleanField(default=True)),
                ('credit_cost', models.PositiveSmallIntegerField(default=1)),
                ('prompt_template', models.CharField(help_text='Path to the prompt template file', max_length=255)),
                ('created_at', models.DateTimeField(auto_now_add=True)),
                ('updated_at', models.DateTimeField(auto_now=True)),
            ],
            options={
                'db_table': 'analysis_types',
                'ordering': ['name'],
            },
        ),
        migrations.CreateModel(
            name='AnalysisRequest',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('analysis_level', models.CharField(choices=[('essential', 'Essential Analysis'), ('deep', 'Deep Analysis')], max_length=20)),
                ('perspective', models.CharField(choices=[('candidate', 'Candidate'), ('employer', 'Employer'), ('both', 'Both')], max_length=20)),
                ('status', models.CharField(choices=[('pending', 'Pending'), ('processing', 'Processing'), ('completed', 'Completed'), ('failed', 'Failed'), ('cancelled', 'Cancelled')], default='pending', max_length=20)),
                ('resume_text', models.TextField()),
                ('job_description', models.TextField()),
                ('resume_file', models.FileField(blank=True, null=True, upload_to='resumes/%Y/%m/%d/')),
                ('credit_cost', models.PositiveSmallIntegerField()),
                ('credit_reservation', models.UUIDField(blank=True, null=True)),
                ('created_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('started_at', models.DateTimeField(blank=True, null=True)),
                ('completed_at', models.DateTimeField(blank=True, null=True)),
                ('task_id', models.CharField(blank=True, max_length=100, null=True)),
                ('error_message', models.TextField(blank=True, null=True)),
                ('overall_score', models.FloatField(blank=True, null=True)),
                ('summary', models.TextField(blank=True, null=True)),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='analysis_requests', to='user_accounts.user')),
            ],
            options={
                'db_table': 'analysis_requests',
                'ordering': ['-created_at'],
            },
        ),
        migrations.CreateModel(
            name='Document',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('title', models.CharField(max_length=255)),
                ('document_type', models.CharField(choices=[('resume', 'Resume'), ('job_description', 'Job Description')], max_length=20)),
                ('content', models.TextField()),
                ('file', models.FileField(blank=True, null=True, upload_to='documents/%Y/%m/%d/')),
                ('file_name', models.CharField(blank=True, max_length=255, null=True)),
                ('file_size', models.PositiveIntegerField(blank=True, null=True)),
                ('content_type', models.CharField(blank=True, max_length=100, null=True)),
                ('word_count', models.PositiveIntegerField(blank=True, null=True)),
                ('page_count', models.PositiveSmallIntegerField(blank=True, null=True)),
                ('metadata', models.JSONField(default=dict)),
                ('created_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('is_saved', models.BooleanField(default=False)),
                ('user', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='documents', to='user_accounts.user')),
            ],
            options={
                'db_table': 'documents',
                'ordering': ['-created_at'],
            },
        ),
        migrations.CreateModel(
            name='AnalysisResult',
            fields=[
                ('id', models.UUIDField(default=uuid.uuid4, editable=False, primary_key=True, serialize=False)),
                ('status', models.CharField(choices=[('pending', 'Pending'), ('processing', 'Processing'), ('completed', 'Completed'), ('failed', 'Failed')], default='pending', max_length=20)),
                ('progress', models.FloatField(default=0.0)),
                ('error_message', models.TextField(blank=True, null=True)),
                ('score', models.FloatField(blank=True, null=True)),
                ('result_data', models.JSONField(default=dict)),
                ('task_id', models.CharField(blank=True, max_length=100, null=True)),
                ('created_at', models.DateTimeField(default=django.utils.timezone.now)),
                ('updated_at', models.DateTimeField(auto_now=True)),
                ('started_at', models.DateTimeField(blank=True, null=True)),
                ('completed_at', models.DateTimeField(blank=True, null=True)),
                ('token_count', models.PositiveIntegerField(blank=True, null=True)),
                ('processing_time', models.FloatField(blank=True, null=True)),
                ('analysis_type', models.ForeignKey(on_delete=django.db.models.deletion.PROTECT, related_name='results', to='analysis.analysistype')),
                ('request', models.ForeignKey(on_delete=django.db.models.deletion.CASCADE, related_name='results', to='analysis.analysisrequest')),
            ],
            options={
                'db_table': 'analysis_results',
                'ordering': ['analysis_type__name'],
                'unique_together': {('request', 'analysis_type')},
            },
        ),
        migrations.AddIndex(
            model_name='analysistype',
            index=models.Index(fields=['slug'], name='analysis_ty_slug_863d28_idx'),
        ),
        migrations.AddIndex(
            model_name='analysistype',
            index=models.Index(fields=['component_type'], name='analysis_ty_compone_2f0a86_idx'),
        ),
        migrations.AddIndex(
            model_name='analysistype',
            index=models.Index(fields=['analysis_level'], name='analysis_ty_analysi_f9a649_idx'),
        ),
        migrations.AddIndex(
            model_name='analysistype',
            index=models.Index(fields=['perspective'], name='analysis_ty_perspec_6b3ef7_idx'),
        ),
        migrations.AddIndex(
            model_name='analysistype',
            index=models.Index(fields=['is_active'], name='analysis_ty_is_acti_3a94ed_idx'),
        ),
        migrations.AddIndex(
            model_name='analysisrequest',
            index=models.Index(fields=['user'], name='analysis_re_user_id_c6cc57_idx'),
        ),
        migrations.AddIndex(
            model_name='analysisrequest',
            index=models.Index(fields=['status'], name='analysis_re_status_cf3da3_idx'),
        ),
        migrations.AddIndex(
            model_name='analysisrequest',
            index=models.Index(fields=['analysis_level'], name='analysis_re_analysi_c05cb2_idx'),
        ),
        migrations.AddIndex(
            model_name='analysisrequest',
            index=models.Index(fields=['perspective'], name='analysis_re_perspec_b6583d_idx'),
        ),
        migrations.AddIndex(
            model_name='analysisrequest',
            index=models.Index(fields=['created_at'], name='analysis_re_created_d72ca9_idx'),
        ),
        migrations.AddIndex(
            model_name='analysisrequest',
            index=models.Index(fields=['task_id'], name='analysis_re_task_id_c26a6e_idx'),
        ),
        migrations.AddIndex(
            model_name='document',
            index=models.Index(fields=['user'], name='documents_user_id_b1473f_idx'),
        ),
        migrations.AddIndex(
            model_name='document',
            index=models.Index(fields=['document_type'], name='documents_documen_96e438_idx'),
        ),
        migrations.AddIndex(
            model_name='document',
            index=models.Index(fields=['created_at'], name='documents_created_c462d9_idx'),
        ),
        migrations.AddIndex(
            model_name='document',
            index=models.Index(fields=['is_saved'], name='documents_is_save_cd18ce_idx'),
        ),
        migrations.AddIndex(
            model_name='analysisresult',
            index=models.Index(fields=['request'], name='analysis_re_request_ca7db9_idx'),
        ),
        migrations.AddIndex(
            model_name='analysisresult',
            index=models.Index(fields=['analysis_type'], name='analysis_re_analysi_ae2aec_idx'),
        ),
        migrations.AddIndex(
            model_name='analysisresult',
            index=models.Index(fields=['status'], name='analysis_re_status_0c9c57_idx'),
        ),
        migrations.AddIndex(
            model_name='analysisresult',
            index=models.Index(fields=['created_at'], name='analysis_re_created_c05775_idx'),
        ),
        migrations.AddIndex(
            model_name='analysisresult',
            index=models.Index(fields=['task_id'], name='analysis_re_task_id_a0cb64_idx'),
        ),
    ]