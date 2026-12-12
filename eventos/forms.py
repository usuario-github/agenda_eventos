from django import forms

from .models import Evento, Inscripcion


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


class InscripcionForm(forms.ModelForm):
    class Meta:
        model = Inscripcion
        fields = ["nombre", "correo", "celular"]
        labels = {
            "nombre": "Nombre completo",
            "correo": "Correo electrónico",
            "celular": "Celular (opcional)",
        }
        widgets = {
            "nombre": forms.TextInput(attrs={"class": "form-control"}),
            "correo": forms.EmailInput(attrs={"class": "form-control"}),
            "celular": forms.TextInput(attrs={"class": "form-control"}),
        }

    def clean_correo(self):
        correo = self.cleaned_data["correo"].lower()
        evento = self.instance.evento
        if evento.inscripciones.filter(correo=correo).exists():
            raise forms.ValidationError("Este correo ya está inscrito en el evento.")
        return correo

    def clean(self):
        datos = super().clean()
        if self.instance.evento.lugares_libres == 0:
            raise forms.ValidationError("Lo sentimos, ya no quedan lugares para este evento.")
        return datos
