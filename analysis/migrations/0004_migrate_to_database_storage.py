# Generated migration for DATABASE-ONLY STORAGE
# ULTRA THINKING: Convert FileField to BinaryField + metadata
# CRITICAL: Migrate existing files from filesystem to AWS RDS PostgreSQL BYTEA

import os
from django.db import migrations, models
from django.utils import timezone


def migrate_files_to_database(apps, schema_editor):
    """
    ULTRA THINKING: Migrate existing resume files to database storage
    CRITICAL: Read files from disk, store as BYTEA in PostgreSQL
    """
    AnalysisRequest = apps.get_model('analysis', 'AnalysisRequest')
    
    migrated_count = 0
    error_count = 0
    
    for analysis_request in AnalysisRequest.objects.all():
        if analysis_request.resume_file:
            try:
                # Get full file path
                file_path = analysis_request.resume_file.path
                
                if os.path.exists(file_path):
                    # Read file binary data
                    with open(file_path, 'rb') as f:
                        file_data = f.read()
                    
                    # Extract metadata
                    filename = os.path.basename(file_path)
                    file_size = len(file_data)
                    
                    # Store in new fields
                    analysis_request.resume_pdf_data = file_data
                    analysis_request.resume_filename = filename
                    analysis_request.resume_file_size = file_size
                    analysis_request.resume_content_type = 'application/pdf'
                    analysis_request.resume_uploaded_at = analysis_request.created_at
                    analysis_request.save()
                    
                    migrated_count += 1
                    print(f"Migrated file: {filename} ({file_size} bytes)")
                    
            except Exception as e:
                error_count += 1
                print(f"Error migrating file for analysis {analysis_request.id}: {e}")
    
    print(f"Migration complete: {migrated_count} files migrated, {error_count} errors")


def reverse_migration(apps, schema_editor):
    """
    ULTRA THINKING: Reverse migration - clear database storage fields
    NOTE: Cannot restore files to filesystem - data will be lost
    """
    AnalysisRequest = apps.get_model('analysis', 'AnalysisRequest')
    
    # Clear database storage fields
    AnalysisRequest.objects.update(
        resume_pdf_data=None,
        resume_filename=None,
        resume_file_size=None,
        resume_content_type=None,
        resume_uploaded_at=None
    )
    
    print("Reversed migration: Database storage fields cleared")


class Migration(migrations.Migration):
    
    dependencies = [
        ('analysis', '0003_alter_analysisrequest_resume_text'),
    ]

    operations = [
        # Add new database storage fields
        migrations.AddField(
            model_name='analysisrequest',
            name='resume_pdf_data',
            field=models.BinaryField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name='analysisrequest',
            name='resume_filename',
            field=models.CharField(blank=True, max_length=255, null=True),
        ),
        migrations.AddField(
            model_name='analysisrequest',
            name='resume_file_size',
            field=models.PositiveIntegerField(blank=True, null=True),
        ),
        migrations.AddField(
            model_name='analysisrequest',
            name='resume_content_type',
            field=models.CharField(blank=True, max_length=100, null=True),
        ),
        migrations.AddField(
            model_name='analysisrequest',
            name='resume_uploaded_at',
            field=models.DateTimeField(blank=True, null=True),
        ),
        
        # Add database indexes for new fields
        migrations.AddIndex(
            model_name='analysisrequest',
            index=models.Index(fields=['resume_filename'], name='analysis_re_resume__6789ab_idx'),
        ),
        migrations.AddIndex(
            model_name='analysisrequest',
            index=models.Index(fields=['resume_uploaded_at'], name='analysis_re_resume__789abc_idx'),
        ),
        
        # Data migration: Move files from filesystem to database
        migrations.RunPython(
            migrate_files_to_database,
            reverse_migration,
        ),
        
        # Remove old FileField (after data migration)
        migrations.RemoveField(
            model_name='analysisrequest',
            name='resume_file',
        ),
    ]