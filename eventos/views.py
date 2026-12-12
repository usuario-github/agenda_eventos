from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import InscripcionForm
from .models import Categoria, Evento, Inscripcion


def inicio(request):
    proximos = (
        Evento.objects.filter(publicado=True, fecha_inicio__gte=timezone.now())
        .select_related("categoria")[:6]
    )
    contexto = {
        "titulo": "Próximos eventos",
        "subtitulo": "Lo que pasa en tu ciudad, en un solo lugar.",
        "eventos": proximos,
    }
    return render(request, "eventos/inicio.html", contexto)


def detalle(request, pk):
    evento = get_object_or_404(
        Evento.objects.select_related("categoria"), pk=pk, publicado=True
    )
    if request.method == "POST":
        form = InscripcionForm(request.POST, instance=Inscripcion(evento=evento))
        if form.is_valid():
            form.save()
            messages.success(request, "¡Listo! Tu inscripción quedó registrada.")
            return redirect("eventos:detalle", pk=evento.pk)
    else:
        form = InscripcionForm()
    return render(request, "eventos/detalle.html", {"evento": evento, "form": form})


def categoria(request, pk):
    categoria = get_object_or_404(Categoria, pk=pk)
    eventos = categoria.eventos.filter(
        publicado=True, fecha_inicio__gte=timezone.now()
    ).select_related("categoria")
    contexto = {
        "titulo": categoria.nombre,
        "subtitulo": f"Próximos eventos de la categoría {categoria.nombre}.",
        "eventos": eventos,
    }
    return render(request, "eventos/inicio.html", contexto)


def acerca(request):
    return render(request, "eventos/acerca.html")
