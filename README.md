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

- Modelo `Post` (`titulo`, `contenido`, `autor`, `fecha_creacion`, `estado`) guardado en SQLite y gestionado desde el panel admin.
- Las páginas de inicio y listado muestran los posts **publicados** consultados con el ORM:
  `Post.objects.filter(estado="publicado").order_by("-fecha_creacion")`.

### Modelo `Post`

| Campo | Tipo | Detalle |
|-------|------|---------|
| `titulo` | `CharField` | Título del post (`__str__` lo devuelve) |
| `contenido` | `TextField` | Cuerpo de la publicación |
| `autor` | `ForeignKey(User)` | Usuario que escribió el post |
| `fecha_creacion` | `DateTimeField` | `auto_now_add=True` |
| `estado` | `CharField` con `choices` | `borrador`, `publicado` o `archivado` |

## Páginas

| URL | Página |
|-----|--------|
| `/` | Inicio |
| `/posts/` | Listado de posts publicados (desde la base de datos) |
| `/acerca/` | Acerca de |
| `/admin/` | Panel de administración (gestión de posts) |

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

## Base de datos y panel admin

La base `db.sqlite3` no se sube al repositorio (está en `.gitignore`), así que hay que crearla aplicando las migraciones:

```bash
python manage.py migrate
```

Crear un superusuario para entrar al panel (pide usuario, email y contraseña):

```bash
python manage.py createsuperuser
```

Levantar el servidor y entrar a http://127.0.0.1:8000/admin/ con ese usuario. Desde **Posts → Agregar post** se cargan las publicaciones.
En el listado del admin se ven el título, autor, estado y fecha de creación, y se puede filtrar por estado o buscar por título.

Solo los posts con estado **Publicado** aparecen en el sitio; los borradores y archivados quedan visibles únicamente en el admin.

Si cambiás el modelo, generá y aplicá las migraciones de nuevo:

```bash
python manage.py makemigrations
python manage.py migrate
```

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
    ├── models.py      # modelo Post
    ├── admin.py       # PostAdmin
    ├── migrations/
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
