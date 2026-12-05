"""Vistas de inicio, registro y autenticación."""
from django.contrib import messages
from django.db import IntegrityError
from django.contrib.auth import login
from django.shortcuts import redirect, render
from posts.models import Post
from .forms import SignupForm

def inicio(request):
    """Muestra la portada con las publicaciones más recientes."""
    publicaciones = Post.objects.select_related("author")[:3]
    return render(request, "inicio.html", {"publicaciones": publicaciones})

def registro(request):
    """Crea una cuenta nueva y deja la sesión iniciada."""
    if request.user.is_authenticated:
        return redirect("inicio")
    if request.method == "POST":
        formulario = SignupForm(request.POST)
        if formulario.is_valid():
            try:
                usuaria = formulario.save()
            except IntegrityError:
                messages.error(request, "No fue posible crear la cuenta. Inténtalo nuevamente.")
            else:
                login(request, usuaria)
                messages.success(request, "¡Bienvenida a la comunidad U.V.A.!")
                return redirect("inicio")
    else:
        formulario = SignupForm()
    return render(request, "users/registro.html", {"formulario": formulario})
