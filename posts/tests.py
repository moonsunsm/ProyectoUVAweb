"""Pruebas unitarias del modelo y de las funciones auxiliares."""
from django.contrib.auth import get_user_model
from django.test import TestCase
from .models import Post
from .services import ResumenPublicaciones, contar_publicaciones, obtener_carreras

User = get_user_model()

class PostTests(TestCase):
    """Verifica operaciones básicas de las publicaciones."""

    def setUp(self):
        """Crea una usuaria y publicaciones de prueba."""
        self.user = User.objects.create_user(username="ana", password="ClaveSegura123")
        self.post1 = Post.objects.create(
            author=self.user, title="Consejos de estudio",
            content="Algunos consejos útiles para estudiar mejor.",
            career="Informática", topic="Estudio",
        )
        self.post2 = Post.objects.create(
            author=self.user, title="Vida universitaria",
            content="Mi experiencia en la universidad durante el primer año.",
            career="Administración", topic="Experiencias",
        )

    def test_contar_publicaciones(self):
        """Comprueba que se cuenten todos los elementos."""
        self.assertEqual(contar_publicaciones([self.post1, self.post2]), 2)

    def test_obtener_carreras_sin_repetir(self):
        """Comprueba que la lista de carreras sea única y ordenada."""
        self.assertEqual(obtener_carreras([self.post1, self.post2]), ["Administración", "Informática"])

    def test_resumen_por_carrera(self):
        """Comprueba que el diccionario agrupe publicaciones por carrera."""
        resumen = ResumenPublicaciones([self.post1, self.post2])
        self.assertEqual(resumen.contar_por_carrera(), {"Informática": 1, "Administración": 1})

    def test_una_usuaria_solo_edita_sus_publicaciones(self):
        """Comprueba que la vista no permita editar publicaciones ajenas."""
        otra = User.objects.create_user(username="luz", password="ClaveSegura123")
        self.client.login(username="luz", password="ClaveSegura123")
        respuesta = self.client.get(f"/publicaciones/{self.post1.pk}/editar/")
        self.assertEqual(respuesta.status_code, 302)
