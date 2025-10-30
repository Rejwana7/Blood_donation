# donor/apps.py
from django.apps import AppConfig

class DonorConfig(AppConfig):
    name = 'donor'

    def ready(self):
        import donor.signals  # This ensures the signals are connected when the app is ready