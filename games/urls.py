from django.urls import path
from . import views

urlpatterns = [
    # Públicas
    path("", views.catalogo, name="catalogo"),
    path("<int:juego_id>/", views.detalle_juego, name="detalle_juego"),
    # Privadas
    path("crear/", views.crear_juego, name="crear_juego"),
    path("mis-juegos/", views.mis_juegos, name="mis_juegos"),
    path("historial/", views.historial, name="historial"),
    path("<int:juego_id>/jugar/", views.jugar, name="jugar"),
    path("<int:juego_id>/editar/", views.editar_juego, name="editar_juego"),
    path("<int:juego_id>/eliminar/", views.eliminar_juego, name="eliminar_juego"),
]
"""
path("juegos/<int:id>/", views.detalle_juego, name="detalle_juego"),
path("juegos/", views.juegos, name="juegos"),

path('configuracion/mis_juegos/', views.mis_juegos, name='mis_juegos'),
path('configuracion/mis_juegos/<int:id>/editar/', views.editar_juego, name='editar_juego'),
path('configuracion/mis_juegos/<int:id>/eliminar/', views.eliminar_juego, name='eliminar_juego'),
path('mis_juegos/<int:id>/editar/', views.editar_juego, name='editar_juego'),
path('configuracion/historial/', views.historial, name='historial'),
"""