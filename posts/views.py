from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import PostForm
from .models import Post


def inicio(request):
    """Página de inicio: bienvenida y últimos posts publicados."""
    ultimos_posts = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")[:3]
    context = {
        "ultimos_posts": ultimos_posts,
    }
    return render(request, "posts/inicio.html", context)


def acerca(request):
    """Página 'Acerca de' con la reseña del autor y el propósito del sitio."""
    return render(request, "posts/acerca.html")


# ===== CRUD de posts =====

def lista_posts(request):
    """Read (listado): todos los posts, con filtro opcional por estado (?estado=publicado)."""
    posts = Post.objects.all().order_by("-fecha_creacion")

    estado = request.GET.get("estado", "")
    estados_validos = [clave for clave, _ in Post.ESTADOS]
    if estado in estados_validos:
        posts = posts.filter(estado=estado)
    else:
        estado = ""

    context = {
        "posts": posts,
        "estados": Post.ESTADOS,
        "estado_actual": estado,
    }
    return render(request, "posts/lista_posts.html", context)


def detalle_post(request, pk):
    """Read (detalle): un post con su imagen, si tiene."""
    post = get_object_or_404(Post, pk=pk)
    return render(request, "posts/detalle_post.html", {"post": post})


def crear_post(request):
    """Create: formulario para crear un post, con carga de imagen."""
    if request.method == "POST":
        # request.FILES trae la imagen subida; sin esto la imagen no se guarda.
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save()
            messages.success(request, f'Se creó el post "{post.titulo}".')
            return redirect("posts:detalle_post", pk=post.pk)
    else:
        form = PostForm()

    context = {
        "form": form,
        "titulo_pagina": "Nuevo post",
        "texto_boton": "Crear post",
    }
    return render(request, "posts/post_form.html", context)


def editar_post(request, pk):
    """Update: edita un post existente y permite cambiar o quitar la imagen."""
    post = get_object_or_404(Post, pk=pk)
    imagen_anterior = post.imagen.name if post.imagen else None

    if request.method == "POST":
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            post = form.save()
            # Si la imagen se reemplazó o se quitó, borramos el archivo viejo del disco.
            imagen_actual = post.imagen.name if post.imagen else None
            if imagen_anterior and imagen_anterior != imagen_actual:
                post.imagen.storage.delete(imagen_anterior)
            messages.success(request, f'Se actualizó el post "{post.titulo}".')
            return redirect("posts:detalle_post", pk=post.pk)
    else:
        form = PostForm(instance=post)

    context = {
        "form": form,
        "post": post,
        "titulo_pagina": "Editar post",
        "texto_boton": "Guardar cambios",
    }
    return render(request, "posts/post_form.html", context)


def eliminar_post(request, pk):
    """Delete: muestra una confirmación (GET) y elimina el post solo al confirmar (POST)."""
    post = get_object_or_404(Post, pk=pk)

    if request.method == "POST":
        titulo = post.titulo
        if post.imagen:
            post.imagen.delete(save=False)
        post.delete()
        messages.success(request, f'Se eliminó el post "{titulo}".')
        return redirect("posts:lista_posts")

    return render(request, "posts/post_confirm_delete.html", {"post": post})
