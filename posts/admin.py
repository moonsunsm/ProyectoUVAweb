"""Configuración del panel de administración para publicaciones."""
from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    """Personaliza la lista de publicaciones en administración."""
    list_display = ("title", "author", "career", "topic", "created_at")
    list_filter = ("career", "topic", "created_at")
    search_fields = ("title", "content", "author__username")
    readonly_fields = ("created_at", "updated_at")
