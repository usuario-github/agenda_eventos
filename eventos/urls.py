from django.urls import path

from . import views

app_name = "eventos"

urlpatterns = [
    path("", views.inicio, name="inicio"),
    path("evento/<int:pk>/", views.detalle, name="detalle"),
    path("categoria/<int:pk>/", views.categoria, name="categoria"),
    path("acerca/", views.acerca, name="acerca"),
]
