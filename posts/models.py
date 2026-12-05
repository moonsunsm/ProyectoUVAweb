"""Modelos de datos de las publicaciones universitarias."""
from django.conf import settings
from django.db import models
from django.utils import timezone

class Post(models.Model):
    """Representa una publicación creada por una estudiante."""

    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="publicaciones",
        verbose_name="autora",
    )
    title = models.CharField("título", max_length=120)
    content = models.TextField("contenido", max_length=5000)
    career = models.CharField("carrera", max_length=100)
    topic = models.CharField("tema", max_length=80)
    created_at = models.DateTimeField("fecha de creación", auto_now_add=True)
    updated_at = models.DateTimeField("última modificación", auto_now=True)

    class Meta:
        """Define el orden de presentación de las publicaciones."""
        ordering = ["-created_at"]

    def __str__(self):
        """Devuelve el título y la autora de la publicación."""
        return f"{self.title} — {self.author.username}"

    def resumen(self, limite=150):
        """Devuelve una versión corta del contenido."""
        if len(self.content) <= limite:
            return self.content
        return self.content[:limite].rstrip() + "..."
