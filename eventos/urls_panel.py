from django.urls import path

from . import views_panel as views

app_name = "panel"

urlpatterns = [
    path("", views.resumen, name="resumen"),
    path("eventos/", views.lista, name="lista"),
    path("nuevo/", views.guardar, name="nuevo"),
    path("<int:pk>/editar/", views.guardar, name="editar"),
    path("<int:pk>/eliminar/", views.eliminar, name="eliminar"),
    path("<int:pk>/inscritos/", views.inscritos, name="inscritos"),
]
