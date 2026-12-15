import shutil
import tempfile
from io import BytesIO

from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase, override_settings
from django.urls import reverse
from PIL import Image

from .models import Post

MEDIA_TEMPORAL = tempfile.mkdtemp()


def imagen_de_prueba(nombre='prueba.png', color='green'):
    """Genera una imagen PNG en memoria para simular una subida."""
    buffer = BytesIO()
    Image.new('RGB', (40, 30), color).save(buffer, format='PNG')
    return SimpleUploadedFile(nombre, buffer.getvalue(), content_type='image/png')


@override_settings(MEDIA_ROOT=MEDIA_TEMPORAL)
class CrudPostsTests(TestCase):
    """Prueba el CRUD completo de posts, incluida la carga de imágenes."""

    @classmethod
    def tearDownClass(cls):
        super().tearDownClass()
        shutil.rmtree(MEDIA_TEMPORAL, ignore_errors=True)

    def setUp(self):
        self.autor = get_user_model().objects.create_user('autor', password='prueba-123')

    def datos_post(self, **extra):
        datos = {
            'titulo': 'Post de prueba',
            'contenido': 'Contenido de prueba',
            'autor': self.autor.pk,
            'estado': 'publicado',
        }
        datos.update(extra)
        return datos

    def test_crear_post_con_imagen(self):
        datos = self.datos_post(imagen=imagen_de_prueba())
        respuesta = self.client.post(reverse('posts:crear_post'), datos)

        post = Post.objects.get()
        self.assertRedirects(respuesta, reverse('posts:detalle_post', args=[post.pk]))
        self.assertTrue(post.imagen.name.startswith('posts/'))
        self.assertTrue(post.imagen.storage.exists(post.imagen.name))

    def test_crear_post_sin_imagen(self):
        self.client.post(reverse('posts:crear_post'), self.datos_post())

        post = Post.objects.get()
        self.assertFalse(post.imagen)
        respuesta = self.client.get(reverse('posts:detalle_post', args=[post.pk]))
        self.assertContains(respuesta, 'Este post no tiene imagen.')

    def test_crear_post_invalido_no_guarda(self):
        respuesta = self.client.post(reverse('posts:crear_post'), self.datos_post(titulo=''))

        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(Post.objects.count(), 0)

    def test_detalle_muestra_la_imagen(self):
        self.client.post(reverse('posts:crear_post'), self.datos_post(imagen=imagen_de_prueba()))
        post = Post.objects.get()

        respuesta = self.client.get(reverse('posts:detalle_post', args=[post.pk]))
        self.assertContains(respuesta, post.imagen.url)
        self.assertContains(respuesta, post.titulo)
        self.assertContains(respuesta, 'Publicado')

    def test_editar_post_cambia_la_imagen_y_borra_la_anterior(self):
        self.client.post(reverse('posts:crear_post'), self.datos_post(imagen=imagen_de_prueba('vieja.png')))
        post = Post.objects.get()
        imagen_vieja = post.imagen.name

        datos = self.datos_post(titulo='Título editado', imagen=imagen_de_prueba('nueva.png', 'blue'))
        respuesta = self.client.post(reverse('posts:editar_post', args=[post.pk]), datos)

        post.refresh_from_db()
        self.assertRedirects(respuesta, reverse('posts:detalle_post', args=[post.pk]))
        self.assertEqual(post.titulo, 'Título editado')
        self.assertNotEqual(post.imagen.name, imagen_vieja)
        self.assertTrue(post.imagen.storage.exists(post.imagen.name))
        self.assertFalse(post.imagen.storage.exists(imagen_vieja))

    def test_eliminar_pide_confirmacion(self):
        self.client.post(reverse('posts:crear_post'), self.datos_post())
        post = Post.objects.get()

        respuesta = self.client.get(reverse('posts:eliminar_post', args=[post.pk]))
        self.assertContains(respuesta, '¿Seguro que querés eliminar')
        self.assertTrue(Post.objects.filter(pk=post.pk).exists())

    def test_eliminar_post_borra_post_e_imagen(self):
        self.client.post(reverse('posts:crear_post'), self.datos_post(imagen=imagen_de_prueba()))
        post = Post.objects.get()
        imagen = post.imagen.name

        respuesta = self.client.post(reverse('posts:eliminar_post', args=[post.pk]))

        self.assertRedirects(respuesta, reverse('posts:lista_posts'))
        self.assertFalse(Post.objects.exists())
        self.assertFalse(post.imagen.storage.exists(imagen))

    def test_listado_y_filtro_por_estado(self):
        Post.objects.create(titulo='Publicado A', contenido='x', autor=self.autor, estado='publicado')
        Post.objects.create(titulo='Borrador B', contenido='x', autor=self.autor, estado='borrador')

        todos = self.client.get(reverse('posts:lista_posts'))
        self.assertContains(todos, 'Publicado A')
        self.assertContains(todos, 'Borrador B')

        publicados = self.client.get(reverse('posts:lista_posts') + '?estado=publicado')
        self.assertContains(publicados, 'Publicado A')
        self.assertNotContains(publicados, 'Borrador B')

    def test_detalle_inexistente_devuelve_404(self):
        respuesta = self.client.get(reverse('posts:detalle_post', args=[999]))
        self.assertEqual(respuesta.status_code, 404)
