# Blog Django

Proyecto base de un blog web desarrollado con Django, como parte de la Diplomatura en Inteligencia Artificial de Coderhouse.

## Descripción

Este repositorio tiene la estructura inicial de un proyecto Django para construir un blog:

- Proyecto Django `blog_project` (con `manage.py` en la raíz).
- App `posts`, registrada en `INSTALLED_APPS` como `posts.apps.PostsConfig`.
- Idioma configurado en español (`es-ar`) y zona horaria `America/Argentina/Buenos_Aires`.

- Sitio navegable con el flujo **Ruta → Vista → Template → Estático**:
  - Rutas de la app en `posts/urls.py`, conectadas desde `blog_project/urls.py` con `include()`.
  - Views basadas en funciones que usan `render()`.
  - Templates con herencia: `base.html` (layout y menú) extendido por `inicio.html`, `acerca.html` y `lista_posts.html`.
  - CSS propio en `posts/static/posts/css/estilos.css`, cargado con `{% static %}`.

Todavía no usa modelos ni base de datos: los posts del listado son de ejemplo y vienen desde la view.

## Páginas

| URL | Página |
|-----|--------|
| `/` | Inicio |
| `/posts/` | Listado de publicaciones (de ejemplo) |
| `/acerca/` | Acerca de |
| `/admin/` | Administración de Django |

Es la evolución web de la versión de consola del blog (Python, POO y JSON): [blog_consola](https://github.com/EmirJussepp/blog_consola).

## Requisitos

- Python 3.12 o superior
- Git

## Instalación

Clonar el repositorio:

```bash
git clone https://github.com/EmirJussepp/blog_django.git
```

Entrar a la carpeta del proyecto:

```bash
cd blog_django
```

Crear el entorno virtual:

```bash
python -m venv venv
```

Activar el entorno virtual:

En Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source venv/bin/activate
```

Instalar las dependencias:

```bash
pip install -r requirements.txt
```

## Ejecución

Levantar el servidor de desarrollo:

```bash
python manage.py runserver
```

Abrir en el navegador: http://127.0.0.1:8000/

Para detener el servidor, presionar `Ctrl + C`.

## Estructura

```
blog_django/
├── manage.py
├── requirements.txt
├── README.md
├── .gitignore
├── blog_project/      # configuración del proyecto
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
└── posts/             # app principal del blog
    ├── urls.py
    ├── views.py
    ├── templates/posts/
    │   ├── base.html
    │   ├── inicio.html
    │   ├── lista_posts.html
    │   └── acerca.html
    └── static/posts/css/
        └── estilos.css
```

## Aplicaciones

- **posts**: aplicación inicial para manejar las publicaciones del blog.

## Autor

Emir Jussepp
