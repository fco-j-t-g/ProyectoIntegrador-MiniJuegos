from django.shortcuts import render
from django.shortcuts import redirect
from django.shortcuts import get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import (Juego, Comentario, Partida)
from .forms import (JuegoForm, ComentarioForm)

# Create your views here.
def catalogo(request):
    busqueda = request.GET.get("q", "")
    juegos = Juego.objects.all()
    if busqueda:
        juegos = juegos.filter(titulo__icontains=busqueda)
    return render(request, "games/catalogo.html", {"juegos": juegos, "busqueda": busqueda, })

def jugar(request, juego_id):
    juego = get_object_or_404(Juego, id=juego_id)
    if request.user.is_authenticated:
        Partida.objects.create(jugador=request.user, juego=juego)
    return render(request, "games/jugar.html", {"juego": juego})

def detalle_juego(request, juego_id):
    juego = get_object_or_404(Juego, id=juego_id)
    juego.visitas += 1
    juego.save(update_fields=["visitas"])
    if request.method == "POST" and request.user.is_authenticated:
        form = ComentarioForm(request.POST)
        if form.is_valid():
            comentario = form.save(commit=False)
            comentario.autor = request.user
            comentario.juego = juego
            comentario.save()
            return redirect("detalle_juego", juego_id=juego.id)
    else:
        form = ComentarioForm()
    comentarios = juego.comentarios.all()
    return render(request, "games/detalle_juego.html", {"juego": juego, "comentarios": comentarios, "form": form, })


@login_required
def mis_juegos(request):
    juegos = request.user.juegos.all()
    return render(request, "games/mis_juegos.html", {"juegos": juegos})

@login_required
def crear_juego(request):
    if request.method == "POST":
        form = JuegoForm(request.POST, request.FILES)
        if form.is_valid():
            juego = form.save(commit=False)
            juego.autor = request.user
            juego.save()
            return redirect("mis_juegos")
    else:
        form = JuegoForm()
    return render(request, "games/crear_juego.html", {"form": form})

@login_required
def editar_juego(request, juego_id):
    juego = get_object_or_404(Juego, id=juego_id, autor=request.user)
    if request.method == "POST":
        form = JuegoForm(request.POST, request.FILES, instance=juego)
        if form.is_valid():
            form.save()
            return redirect("mis_juegos")
    else:
        form = JuegoForm(instance=juego)
    return render(request, "games/editar_juego.html", {"form": form, "juego": juego})

@login_required
def eliminar_juego(request,juego_id):
    juego = get_object_or_404(Juego, id= juego_id, autor=request.user)
    if request.method == "POST":
        juego.delete()
        return redirect("mis_juegos")
    return render(request, "games/eliminar_juego.html", {"juego": juego})


@login_required
def historial(request):
    partidas = request.user.partidas.all()
    return render(request, "games/historial.html", {"partidas": partidas})