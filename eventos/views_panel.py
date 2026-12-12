from django.contrib import messages
from django.contrib.admin.views.decorators import staff_member_required
from django.db.models import Count
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone

from .forms import EventoForm
from .models import Categoria, Evento, Inscripcion


@staff_member_required
def lista(request):
    eventos = (
        Evento.objects.select_related("categoria")
        .annotate(inscritos=Count("inscripciones"))
        .order_by("-fecha_inicio")
    )
    return render(request, "eventos/panel/lista.html", {"eventos": eventos})


@staff_member_required
def guardar(request, pk=None):
    evento = get_object_or_404(Evento, pk=pk) if pk else None
    if request.method == "POST":
        form = EventoForm(request.POST, request.FILES, instance=evento)
        if form.is_valid():
            form.save()
            messages.success(request, "Evento guardado.")
            return redirect("panel:lista")
    else:
        form = EventoForm(instance=evento)
    return render(request, "eventos/panel/formulario.html", {"form": form, "evento": evento})


@staff_member_required
def eliminar(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    if request.method == "POST":
        evento.delete()
        messages.success(request, f"Se eliminó «{evento.titulo}».")
        return redirect("panel:lista")
    return render(request, "eventos/panel/eliminar.html", {"evento": evento})


@staff_member_required
def resumen(request):
    eventos = Evento.objects.all()
    proximos = eventos.filter(fecha_inicio__gte=timezone.now())
    contexto = {
        "total": eventos.count(),
        "publicados": eventos.filter(publicado=True).count(),
        "inscritos": Inscripcion.objects.count(),
        "por_venir": proximos.count(),
        "siguientes": proximos.select_related("categoria")
        .annotate(inscritos=Count("inscripciones"))
        .order_by("fecha_inicio")[:5],
        "categorias": Categoria.objects.annotate(cantidad=Count("eventos")).order_by("-cantidad"),
    }
    return render(request, "eventos/panel/resumen.html", contexto)


@staff_member_required
def inscritos(request, pk):
    evento = get_object_or_404(Evento, pk=pk)
    contexto = {"evento": evento, "inscripciones": evento.inscripciones.all()}
    return render(request, "eventos/panel/inscritos.html", contexto)
