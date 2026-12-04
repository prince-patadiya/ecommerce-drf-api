from django.apps import AppConfig


class BoteConfig(AppConfig):
    name = 'bote'

    def ready(self):
        import bote.signals
        
