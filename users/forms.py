"""Formulario de registro de nuevas usuarias."""
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

class SignupForm(UserCreationForm):
    """Registra una cuenta y valida correo electrónico."""

    email = forms.EmailField(required=True, label="Correo electrónico")

    class Meta:
        """Define los campos del formulario de registro."""
        model = User
        fields = ("username", "email", "password1", "password2")

    def clean_email(self):
        """Evita registrar un correo que ya esté en uso."""
        email = self.cleaned_data["email"].strip().lower()
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError("Este correo electrónico ya está registrado.")
        return email
