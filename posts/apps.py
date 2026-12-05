"""Configuración de la aplicación de publicaciones."""
from django.apps import AppConfig

class PostsConfig(AppConfig):
    """Registra la aplicación de publicaciones."""
    default_auto_field = "django.db.models.BigAutoField"
    name = "posts"
