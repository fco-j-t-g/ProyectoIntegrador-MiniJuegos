from django.shortcuts import render
from games.models import Juego

# Create your views here.
def inicio(request):
    juegos = Juego.objects.filter(destacado=True)[:5]
    return render(request, "core/index.html", {"juegos": juegos})

def nosotros(request):
    return render(request, 'core/nosotros.html')

def extra(request):
    return render(request, 'core/extra.html')