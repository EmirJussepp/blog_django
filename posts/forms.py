from django import forms

from .models import Post


class PostForm(forms.ModelForm):
    """Formulario para crear y editar posts, basado en el modelo Post."""

    class Meta:
        model = Post
        fields = ['titulo', 'contenido', 'autor', 'estado', 'imagen']
        labels = {
            'titulo': 'Título',
            'contenido': 'Contenido',
            'autor': 'Autor',
            'estado': 'Estado',
            'imagen': 'Imagen (opcional)',
        }
        widgets = {
            'titulo': forms.TextInput(attrs={'placeholder': 'Ej: Mi primer post con Django'}),
            'contenido': forms.Textarea(attrs={'rows': 8, 'placeholder': 'Escribí el contenido del post...'}),
            'imagen': forms.ClearableFileInput(attrs={'accept': 'image/*'}),
        }
