from django.urls import path
 
from . import views_practica as views
 
app_name = 'practica'
 
urlpatterns = [
    path('', views.indice, name='indice'),
    path('hola/<str:nombre>/', views.hola, name='hola'),
    path('doble/<int:numero>/', views.doble, name='doble'),
    path('verificar/<int:numero>/', views.par_o_impar, name='verificar_par'),
    path('evento/<slug:slug>/', views.evento, name='evento'),
    path('agenda/<int:anio>/<int:mes>/', views.por_mes, name='por_mes'),
    path('buscar/', views.buscar, name='buscar'),
    path('ir-al-inicio/', views.ir_al_inicio, name='ir_al_inicio'),
    path('api/evento/', views.api_evento, name='api_evento'),
]