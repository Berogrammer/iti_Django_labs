from django.apps import AppConfig


class ItianConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'itian'

    def ready(self):
        import itian.signals  # noqa: F401

