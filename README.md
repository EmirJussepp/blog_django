# Blog Django

Blog web desarrollado con Django como proyecto de la Diplomatura en Inteligencia Artificial de Coderhouse.
Es la evolución web de la versión de consola del blog (Python, POO y JSON): [blog_consola](https://github.com/EmirJussepp/blog_consola).

## Qué incluye

- Proyecto Django `blog_project` y app `posts` (registrada como `posts.apps.PostsConfig`), en español (`es-ar`) y con zona horaria `America/Argentina/Buenos_Aires`.
- Flujo **Ruta → Vista → Template → Estático**: URLs de la app con `include()`, views con `render()`, templates que heredan de `base.html` y CSS propio cargado con `{% static %}`.
- Modelo `Post` en SQLite, administrable desde `/admin/`.
- **CRUD completo de posts desde el sitio**, con carga de **imágenes**.

## Requisitos

- Python 3.12 o superior
- Git

## Instalación

Clonar el repositorio y entrar a la carpeta:

```bash
git clone https://github.com/EmirJussepp/blog_django.git
cd blog_django
```

Crear y activar el entorno virtual:

```bash
python -m venv venv
```

En Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

En Linux o macOS:

```bash
source venv/bin/activate
```

Instalar las dependencias (incluye Django y Pillow):

```bash
pip install -r requirements.txt
```

Crear la base de datos aplicando las migraciones (`db.sqlite3` no se sube al repo):

```bash
python manage.py migrate
```

## Ejecución

```bash
python manage.py runserver
```

Abrir en el navegador: http://127.0.0.1:8000/ — para detener el servidor, `Ctrl + C`.

## CRUD de posts

Todas las operaciones se hacen desde el propio sitio (menú **Posts** y botón **+ Nuevo post**):

| Operación | URL | View | Template |
|-----------|-----|------|----------|
| Listar (Read) | `/posts/` | `lista_posts` | `lista_posts.html` |
| Ver detalle (Read) | `/posts/<id>/` | `detalle_post` | `detalle_post.html` |
| Crear (Create) | `/posts/crear/` | `crear_post` | `post_form.html` |
| Editar (Update) | `/posts/<id>/editar/` | `editar_post` | `post_form.html` |
| Eliminar (Delete) | `/posts/<id>/eliminar/` | `eliminar_post` | `post_confirm_delete.html` |

- El formulario es `PostForm` (`posts/forms.py`), un `ModelForm` del modelo `Post` con los campos `titulo`, `contenido`, `autor`, `estado` e `imagen`.
- El listado muestra todos los posts y se puede filtrar por estado: `/posts/?estado=publicado`, `borrador` o `archivado`.
- Para eliminar, primero se muestra una página de confirmación; el post solo se borra al confirmar (POST).
- La página de inicio muestra los últimos 3 posts **publicados**.
- Después de crear, editar o eliminar se muestra un mensaje de confirmación.

### Modelo `Post`

| Campo | Tipo | Detalle |
|-------|------|---------|
| `titulo` | `CharField` | Título del post (`__str__` lo devuelve) |
| `contenido` | `TextField` | Cuerpo de la publicación |
| `autor` | `ForeignKey(User)` | Usuario que escribió el post |
| `fecha_creacion` | `DateTimeField` | `auto_now_add=True` |
| `estado` | `CharField` con `choices` | `borrador`, `publicado` o `archivado` |
| `imagen` | `ImageField` | `upload_to='posts/'`, opcional (`null=True, blank=True`) |

## Manejo de imágenes

**Dependencia nueva:** [Pillow](https://pypi.org/project/Pillow/), necesaria para usar `ImageField`. Se instaló con `pip install Pillow` y está en `requirements.txt`.

Configuración:

1. **Modelo:** `imagen = models.ImageField(upload_to='posts/', null=True, blank=True)`. Las imágenes se guardan en `media/posts/` y son opcionales.
2. **`settings.py`:**
   ```python
   MEDIA_URL = '/media/'
   MEDIA_ROOT = BASE_DIR / 'media'
   ```
3. **`blog_project/urls.py`:** en desarrollo (`DEBUG = True`) Django sirve los archivos subidos:
   ```python
   if settings.DEBUG:
       urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
   ```
4. **Views:** crear y editar instancian el formulario con los datos y los archivos: `PostForm(request.POST, request.FILES)`.
5. **Template:** el `<form>` de `post_form.html` usa `enctype="multipart/form-data"`; sin esto la imagen no llega al servidor.
6. **Mostrar la imagen:** el listado y el detalle usan `{% if post.imagen %}` antes de `{{ post.imagen.url }}`, así un post sin imagen no rompe el template.
7. **Limpieza de archivos:** al reemplazar o quitar la imagen de un post, o al eliminar el post, también se borra el archivo viejo de `media/posts/`.

Las imágenes subidas no se versionan: `media/` está en `.gitignore` (solo se conserva la carpeta vacía `media/posts/`).

### Cómo probar la carga de imágenes

1. Levantar el servidor y entrar a http://127.0.0.1:8000/posts/crear/.
2. Completar el formulario, elegir una imagen y tocar **Crear post**: redirige al detalle y se ve la imagen.
3. Verificar que el archivo quedó en `media/posts/` y que se abre en `http://127.0.0.1:8000/media/posts/<nombre>`.
4. Tocar **Editar**, elegir otra imagen y guardar: se muestra la nueva. Con la casilla "Limpiar" se puede quitar.
5. Crear un post **sin** imagen: el detalle muestra "Este post no tiene imagen."
6. Tocar **Eliminar**: aparece la confirmación y, al confirmar, vuelve al listado.

### Tests automáticos

El CRUD con imágenes está cubierto por tests (`posts/tests.py`) que usan una carpeta media temporal:

```bash
python manage.py test posts
```

## Panel admin

Crear un superusuario (pide usuario, email y contraseña):

```bash
python manage.py createsuperuser
```

Entrar a http://127.0.0.1:8000/admin/ con ese usuario. En **Posts** se ven título, autor, estado y fecha de creación, con filtro por estado y búsqueda por título.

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
├── media/
│   └── posts/              # imágenes subidas (no se versionan)
├── blog_project/           # configuración del proyecto
│   ├── settings.py         # MEDIA_URL y MEDIA_ROOT
│   └── urls.py             # include() de posts + media en desarrollo
└── posts/                  # app principal del blog
    ├── models.py           # modelo Post (con ImageField)
    ├── forms.py            # PostForm (ModelForm)
    ├── admin.py            # PostAdmin
    ├── views.py            # views del CRUD
    ├── urls.py             # rutas del CRUD
    ├── tests.py            # tests del CRUD con imágenes
    ├── migrations/
    ├── templates/posts/
    │   ├── base.html
    │   ├── inicio.html
    │   ├── acerca.html
    │   ├── lista_posts.html
    │   ├── detalle_post.html
    │   ├── post_form.html
    │   └── post_confirm_delete.html
    └── static/posts/css/
        └── estilos.css
```

## Autor

Emir Jussepp
