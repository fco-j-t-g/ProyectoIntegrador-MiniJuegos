from django.shortcuts import render, redirect
from django.contrib.auth import update_session_auth_hash
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm
from .forms import (RegistroForm, PerfilForm, CuentaForm)

# Create your views here.

# Subpágina: perfil del usuario
@login_required
def perfil(request):
    profile = request.user.profile
    if request.method == "POST":
        form = PerfilForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect("perfil")
    else:
        form = PerfilForm(instance=profile)
    return render(request, "accounts/perfil.html", {"form": form, "profile": profile})

# Subpágina: información general de la cuenta
@login_required
def cuenta(request):
    if request.method == "POST":
        form = CuentaForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            return redirect("cuenta")
    else:
        form = CuentaForm(instance=request.user)
    return render(request, "accounts/cuenta.html", {"form": form})

@login_required
def cambiar_password(request):
    if request.method == "POST":
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            user = form.save()
            update_session_auth_hash(request, user)
            return redirect("perfil")
    else:
        form = PasswordChangeForm(request.user)
    return render(request, "accounts/cambiar_password.html", {"form": form})

@login_required
def eliminar_cuenta(request):
    if request.method == "POST":
        request.user.delete()
        return redirect("catalogo")
    return render(request, "accounts/eliminar_cuenta.html")

def registro(request):
    if request.method == "POST":
        form = RegistroForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
            form = RegistroForm()
    return render(request, 'accounts/registro.html',{'form': form})