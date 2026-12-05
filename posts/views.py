"""Vistas para las operaciones CRUD de publicaciones."""
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import ValidationError
from django.db import IntegrityError
from django.shortcuts import get_object_or_404, redirect, render
from .forms import PostForm
from .models import Post
from .services import ResumenPublicaciones, obtener_carreras

def lista_publicaciones(request):
    """Muestra las publicaciones públicas y permite filtrar por carrera."""
    publicaciones = Post.objects.select_related("author").all()
    carrera = request.GET.get("carrera", "").strip()
    if carrera:
        publicaciones = publicaciones.filter(career__icontains=carrera)
    carreras = obtener_carreras(Post.objects.all())
    resumen = ResumenPublicaciones(publicaciones)
    return render(request, "posts/lista.html", {
        "publicaciones": publicaciones,
        "carreras": carreras,
        "carrera_seleccionada": carrera,
        "total_por_carrera": resumen.contar_por_carrera(),
    })

def detalle_publicacion(request, pk):
    """Muestra el detalle de una publicación; maneja IDs inexistentes."""
    try:
        publicacion = Post.objects.select_related("author").get(pk=pk)
    except Post.DoesNotExist:
        messages.error(request, "La publicación que buscas no existe.")
        return redirect("lista_publicaciones")
    return render(request, "posts/detalle.html", {"publicacion": publicacion})

@login_required
def crear_publicacion(request):
    """Permite a una usuaria autenticada crear una publicación."""
    if request.method == "POST":
        formulario = PostForm(request.POST)
        if formulario.is_valid():
            try:
                publicacion = formulario.save(commit=False)
                publicacion.author = request.user
                publicacion.save()
            except (IntegrityError, ValidationError) as error:
                messages.error(request, f"No se pudo guardar la publicación: {error}")
            else:
                messages.success(request, "¡Tu publicación se creó correctamente!")
                return redirect("detalle_publicacion", pk=publicacion.pk)
    else:
        formulario = PostForm()
    return render(request, "posts/formulario.html", {
        "formulario": formulario,
        "titulo_pagina": "Crear publicación",
    })

@login_required
def editar_publicacion(request, pk):
    """Permite editar únicamente una publicación de la usuaria actual."""
    try:
        publicacion = Post.objects.get(pk=pk, author=request.user)
    except Post.DoesNotExist:
        messages.error(request, "No existe esa publicación tuya o no tienes permiso para editarla.")
        return redirect("lista_publicaciones")

    if request.method == "POST":
        formulario = PostForm(request.POST, instance=publicacion)
        if formulario.is_valid():
            formulario.save()
            messages.success(request, "La publicación se actualizó correctamente.")
            return redirect("detalle_publicacion", pk=publicacion.pk)
    else:
        formulario = PostForm(instance=publicacion)
    return render(request, "posts/formulario.html", {
        "formulario": formulario,
        "titulo_pagina": "Editar publicación",
    })

@login_required
def eliminar_publicacion(request, pk):
    """Elimina una publicación solo si pertenece a la usuaria actual."""
    publicacion = get_object_or_404(Post, pk=pk, author=request.user)
    if request.method == "POST":
        publicacion.delete()
        messages.success(request, "La publicación se eliminó correctamente.")
        return redirect("lista_publicaciones")
    return render(request, "posts/confirmar_eliminar.html", {"publicacion": publicacion})
