from django.urls import path
from django.contrib.auth.views import LoginView
from django.contrib.auth.views import LogoutView
from. import views

urlpatterns = [

    path("registro/", views.registro, name="registro"),
    path("login/", LoginView.as_view(template_name="accounts/login.html"), name="login"),
    path("logout/", LogoutView.as_view(next_page="inicio"), name="logout"),
    path("profile/", views.perfil, name="perfil"),
    path("cuenta/", views.cuenta, name="cuenta"),
    path("password/", views.cambiar_password, name="cambiar_password"),
    path("eliminar/", views.eliminar_cuenta, name="eliminar_cuenta"),
]