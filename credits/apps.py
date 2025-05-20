from django.apps import AppConfig


class CreditsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'credits'
    
    def ready(self):
        """
        Import any signal handlers when the app is ready.
        """
        import credits.signals