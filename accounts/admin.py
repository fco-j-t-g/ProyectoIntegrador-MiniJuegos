from django.contrib import admin
from .models import Profile

# Modelo ejemplo
"""

# Modelo Juego
@admin.register(Juego)
class JuegoAdmin(admin.ModelAdmin):
    list_display = ("titulo", "usuario", "genero", "destacado", "valoracion", "fecha_creacion")
    search_fields = ("titulo", "usuario__username", "genero")
    list_filter = ("genero", "destacado")
    ordering = ("-fecha_creacion",)

    # Mostrar miniatura de imagen en el admin
    def imagen_preview(self, obj):
        if obj.imagen:
            return f'<img src="{obj.imagen.url}" width="50" height="50" />'
        return "Sin imagen"
    imagen_preview.allow_tags = True
    imagen_preview.short_description = "Portada"

# Modelo Partida
@admin.register(Partida)
class PartidaAdmin(admin.ModelAdmin):
    list_display = ("usuario", "juego", "fecha", "progreso", "puntuacion", "tiempo")
    search_fields = ("usuario__username", "juego__titulo")
    list_filter = ("fecha", "juego")
    ordering = ("-fecha",)
"""
# Modelo Profile
@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "bio")
    search_fields = ("user__username", "bio")
