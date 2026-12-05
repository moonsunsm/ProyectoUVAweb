"""Formularios para crear y modificar publicaciones."""
from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    """Valida los datos que se guardan en una publicación."""

    class Meta:
        """Relaciona el formulario con el modelo Post."""
        model = Post
        fields = ["title", "career", "topic", "content"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "Ej. Consejos para primer ingreso"}),
            "career": forms.TextInput(attrs={"placeholder": "Ej. Ingeniería Informática"}),
            "topic": forms.TextInput(attrs={"placeholder": "Ej. Vida universitaria"}),
            "content": forms.Textarea(attrs={"rows": 7, "placeholder": "Comparte tu experiencia o consulta..."}),
        }

    def clean_title(self):
        """Comprueba que el título tenga al menos cinco caracteres."""
        title = self.cleaned_data["title"].strip()
        if len(title) < 5:
            raise forms.ValidationError("El título debe tener al menos 5 caracteres.")
        return title

    def clean_content(self):
        """Evita guardar publicaciones con contenido vacío."""
        content = self.cleaned_data["content"].strip()
        if len(content) < 10:
            raise forms.ValidationError("El contenido debe tener al menos 10 caracteres.")
        return content
