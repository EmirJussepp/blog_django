from django.shortcuts import render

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


def lista_posts(request):
    """Listado de posts publicados, consultados desde la base de datos con el ORM."""
    posts = Post.objects.filter(estado="publicado").order_by("-fecha_creacion")
    context = {
        "posts": posts,
    }
    return render(request, "posts/lista_posts.html", context)
