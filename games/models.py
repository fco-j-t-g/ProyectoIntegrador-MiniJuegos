from django.db import models
from django.conf import settings
from django.core.validators import (MinValueValidator, MaxValueValidator)

# Create your models here.
class Juego(models.Model):
    GENERO_CHOICES = [
        ("ACTION", "Acción"),
        ("AVENTURA", "Aventura"),
        ("RPG", "RPG"),
        ("PUZZLE", "Puzzle"),
        ("TERROR", "Terror"),
        ("PLATAFORMAS", "Plataformas"),
    ]
    autor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="juegos")
    titulo = models.CharField(max_length=100)
    descripcion = models.TextField(blank=True)
    genero = models.CharField(max_length=20, choices=GENERO_CHOICES, default="ACTION")
    imagen = models.ImageField(upload_to="juegos/img/", null=True, blank=True)
    archivo = models.FileField(upload_to="juegos/files/", null=True, blank=True)
    url_descarga = models.URLField(blank=True)
    url_video = models.URLField(blank=True)
    visitas = models.PositiveIntegerField(default=0)
    destacado = models.BooleanField(default=False)
    fecha_creacion = models.DateTimeField(auto_now_add=True)
    fecha_actualizacion = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "Juego"
        verbose_name_plural = "Juegos"
        ordering = ["-fecha_creacion"]

    def __str__(self):
        return f"{self.titulo} ({self.autor.username})"

    def get_imagen_url(self):
        if self.imagen:
            return self.imagen.url
        return "/static/img/default.svg"

class Partida(models.Model):
    jugador = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name= "partidas")
    juego = models.ForeignKey(Juego, on_delete=models.CASCADE, related_name= "partidas")
    fecha = models.DateTimeField(auto_now_add=True)
    progreso = models.IntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    puntuacion = models.IntegerField(default=0)
    tiempo_jugado = models.PositiveIntegerField(default=0)  # minutos jugados
    class Meta:
        verbose_name = "Partida"
        verbose_name_plural = "Partidas"
        ordering = ["-fecha"]
    def __str__(self):
        return f"{self.jugador.username} - {self.juego.titulo} ({self.fecha})"

class Comentario(models.Model):
    autor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name= "comentarios")
    juego = models.ForeignKey(Juego, on_delete=models.CASCADE, related_name='comentarios')
    contenido = models.TextField()
    fecha = models.DateTimeField(auto_now_add=True)
    class Meta:
        verbose_name = "Comentario"
        verbose_name_plural = "Comentarios"
        ordering = ["-fecha"]
    def __str__(self):
        return f"{self.autor.username} - {self.juego.titulo}"

class Valoracion(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name= "valoraciones")
    juego = models.ForeignKey(Juego, on_delete=models.CASCADE, related_name= "valoraciones")
    puntuacion = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    fecha = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["usuario", "juego"], name="valoracion_unica")]
        verbose_name = "Valoración"
        verbose_name_plural = "Valoraciones"
    def __str__(self):
        return f"{self.usuario.username} - {self.juego.titulo} ({self.puntuacion})"

class Favorito(models.Model):
    usuario = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name= "favoritos")
    juego = models.ForeignKey(Juego, on_delete=models.CASCADE, related_name= "favoritos")
    fecha = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=['usuario', 'juego'], name='favorito_unico')]
        ordering = ['-fecha']
    def __str__(self):
        return f"{self.usuario.username} ❤️ {self.juego.titulo}"
