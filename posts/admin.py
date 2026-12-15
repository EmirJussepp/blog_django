from django.contrib import admin

from .models import Post


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('titulo', 'autor', 'estado', 'fecha_creacion')
    list_filter = ('estado', 'autor', 'fecha_creacion')
    search_fields = ('titulo', 'contenido')
    list_editable = ('estado',)
    date_hierarchy = 'fecha_creacion'
