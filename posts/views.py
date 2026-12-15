from django.shortcuts import render


def inicio(request):
    """Página de inicio del blog."""
    return render(request, 'posts/inicio.html')


def acerca(request):
    """Página 'Acerca de' con la reseña del autor y el propósito del sitio."""
    return render(request, 'posts/acerca.html')


def lista_posts(request):
    """Listado de publicaciones de ejemplo (todavía sin base de datos)."""
    posts = [
        {
            'titulo': 'De la consola a la web',
            'autor': 'Emir Jussepp',
            'fecha': '15/12/2026',
            'resumen': 'Cómo el blog pasó de un programa de consola con JSON a un proyecto Django.',
        },
        {
            'titulo': 'Ruta, vista, template y estático',
            'autor': 'Emir Jussepp',
            'fecha': '15/12/2026',
            'resumen': 'El recorrido que hace Django desde que llega una URL hasta que se ve la página con su CSS.',
        },
        {
            'titulo': 'Automatizar con IA sin perder el control',
            'autor': 'Emir Jussepp',
            'fecha': '15/12/2026',
            'resumen': 'Por qué conviene que la IA proponga y una persona decida en los flujos que tocan clientes.',
        },
    ]
    return render(request, 'posts/lista_posts.html', {'posts': posts})
