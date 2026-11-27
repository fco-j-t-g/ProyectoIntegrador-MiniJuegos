from django.shortcuts import render
from django.contrib.auth import get_user_model
from games.models import Juego, Comentario, Partida
User = get_user_model()
# Create your views here.
def inicio(request):

    destacados = Juego.objects.filter(
        destacado=True
    )[:6]

    recientes = Juego.objects.all()[:6]
    total_juegos = Juego.objects.count()
    total_usuarios = User.objects.count()
    total_comentarios = Comentario.objects.count()
    total_partidas = Partida.objects.count()
    return render(
        request,
        "core/index.html",
        {
            "destacados": destacados,
            "recientes": recientes,

            "total_juegos": total_juegos,
            "total_partidas": total_partidas,
            "total_usuarios": total_usuarios,
            "total_comentarios": total_comentarios,
        }
    )

def nosotros(request):
    return render(request, 'core/nosotros.html')

def extra(request):
    return render(request, 'core/extra.html')