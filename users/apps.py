"""Configuración de la aplicación de cuentas."""
from django.apps import AppConfig

class UsersConfig(AppConfig):
    """Registra la aplicación de cuentas."""
    default_auto_field = "django.db.models.BigAutoField"
    name = "users"
