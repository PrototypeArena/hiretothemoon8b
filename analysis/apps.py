from django.apps import AppConfig


class AnalysisConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'analysis'
    
    def ready(self):
        """
        Import any signal handlers when the app is ready.
        """
        import analysis.signals