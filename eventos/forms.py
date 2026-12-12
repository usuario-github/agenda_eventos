from django import forms

from .models import Evento


class EventoForm(forms.ModelForm):
    class Meta:
        model = Evento
        fields = ["titulo", "categoria", "descripcion", "fecha_inicio",
                  "lugar", "cupo", "imagen", "publicado"]
        labels = {
            "titulo": "Título",
            "categoria": "Categoría",
            "descripcion": "Descripción",
            "fecha_inicio": "Fecha y hora",
        }
        widgets = {
            "titulo": forms.TextInput(attrs={"class": "form-control"}),
            "categoria": forms.Select(attrs={"class": "form-select"}),
            "descripcion": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "fecha_inicio": forms.DateTimeInput(
                attrs={"class": "form-control", "type": "datetime-local"},
                format="%Y-%m-%dT%H:%M",
            ),
            "lugar": forms.TextInput(attrs={"class": "form-control"}),
            "cupo": forms.NumberInput(attrs={"class": "form-control"}),
            "imagen": forms.ClearableFileInput(attrs={"class": "form-control"}),
            "publicado": forms.CheckboxInput(attrs={"class": "form-check-input"}),
        }
