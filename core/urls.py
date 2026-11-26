from django.urls import path
from . import views

urlpatterns = [
    path('', views.inicio, name='inicio'),
    path('extra/', views.extra, name='extra'),
    path('nosotros/', views.nosotros, name='nosotros'),
]