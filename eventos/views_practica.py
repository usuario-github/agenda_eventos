from django.http import Http404, HttpResponse, JsonResponse
from django.shortcuts import redirect
from django.utils.html import escape

def indice(request):
    return HttpResponse('Laboratorio de rutas: prueba /practica/hola/Ana/')

def hola(request, nombre):
    return HttpResponse(f'Hola, {escape(nombre)}. Bienvenido a la agenda.') 

def doble(request, numero):
    return HttpResponse(f'El doble de {numero} es {numero * 2}.')

def par_o_impar(request, numero):
    if numero % 2 == 0:
        return HttpResponse(f'El numero {numero} es Par.')
    else:
        return HttpResponse(f'El numero {numero} es Impar.')

def evento(request, slug):
    titulo = slug.replace('-', ' ').capitalize()
    return HttpResponse(f'Ficha del evento: {titulo}')

def por_mes(request, anio, mes):
    if not 1 <= mes <= 12:
        raise Http404('Ese mes no existe')
    return HttpResponse(f'Eventos de {mes:02d}/{anio}')

def buscar(request):
    texto = request.GET.get('q', '')
    if not texto:
        return HttpResponse('Escribe algo después de ?q= para buscar.')
    return HttpResponse(f'Buscando eventos con «{escape(texto)}»')

def ir_al_inicio(request):
    return redirect('eventos:inicio')

def api_evento(request):
    datos = {'titulo': 'Feria del libro', 'cupo': 50, 'gratis': True}
    return JsonResponse(datos)