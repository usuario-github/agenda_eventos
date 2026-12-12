from django.contrib import admin
from django.utils import timezone

from .models import Categoria, Evento, Inscripcion

admin.site.site_header = "Agenda de eventos"
admin.site.site_title = "Agenda de eventos"
admin.site.index_title = "Panel de administración"


class EventoInline(admin.TabularInline):
    model = Evento
    fields = ["titulo", "fecha_inicio", "lugar", "publicado"]
    extra = 0
    show_change_link = True


class InscripcionInline(admin.TabularInline):
    model = Inscripcion
    fields = ["nombre", "correo", "celular", "creado"]
    readonly_fields = ["creado"]
    extra = 0


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ["nombre", "total_eventos"]
    search_fields = ["nombre"]
    inlines = [EventoInline]

    @admin.display(description="eventos")
    def total_eventos(self, obj):
        return obj.eventos.count()


@admin.register(Evento)
class EventoAdmin(admin.ModelAdmin):
    list_display = ["titulo", "categoria", "fecha_inicio", "lugar", "cupo", "publicado", "es_proximo"]
    list_filter = ["publicado", "categoria"]
    search_fields = ["titulo", "lugar"]
    date_hierarchy = "fecha_inicio"
    list_editable = ["publicado"]
    list_select_related = ["categoria"]
    readonly_fields = ["creado", "actualizado"]
    fieldsets = [
        (None, {"fields": ["titulo", "categoria", "descripcion", "imagen"]}),
        ("Cuándo y dónde", {"fields": ["fecha_inicio", "lugar", "cupo"]}),
        ("Publicación", {"fields": ["publicado", "creado", "actualizado"]}),
    ]
    actions = ["publicar", "ocultar"]
    inlines = [InscripcionInline]

    @admin.display(boolean=True, description="¿próximo?", ordering="fecha_inicio")
    def es_proximo(self, obj):
        return obj.fecha_inicio >= timezone.now()

    @admin.action(description="Publicar los eventos seleccionados")
    def publicar(self, request, queryset):
        total = queryset.update(publicado=True)
        self.message_user(request, f"{total} eventos publicados.")

    @admin.action(description="Ocultar los eventos seleccionados")
    def ocultar(self, request, queryset):
        total = queryset.update(publicado=False)
        self.message_user(request, f"{total} eventos ocultos.")


@admin.register(Inscripcion)
class InscripcionAdmin(admin.ModelAdmin):
    list_display = ["nombre", "correo", "evento", "creado"]
    list_filter = ["evento"]
    search_fields = ["nombre", "correo"]
    list_select_related = ["evento"]
