"""Pruebas unitarias de registro de usuarias."""
from django.test import TestCase
from django.contrib.auth.models import User
from .forms import SignupForm

class SignupFormTests(TestCase):
    """Comprueba las validaciones principales del registro."""

    def test_registro_valido(self):
        """Acepta datos correctos para una cuenta."""
        datos = {
            "username": "estudiante1",
            "email": "estudiante@example.com",
            "password1": "UnaClaveSegura123!",
            "password2": "UnaClaveSegura123!",
        }
        formulario = SignupForm(data=datos)
        self.assertTrue(formulario.is_valid())

    def test_correo_duplicado(self):
        """Rechaza un correo electrónico ya registrado."""
        User.objects.create_user(username="otra", email="repetido@example.com", password="Clave123!")
        datos = {
            "username": "estudiante2",
            "email": "repetido@example.com",
            "password1": "UnaClaveSegura123!",
            "password2": "UnaClaveSegura123!",
        }
        formulario = SignupForm(data=datos)
        self.assertFalse(formulario.is_valid())
