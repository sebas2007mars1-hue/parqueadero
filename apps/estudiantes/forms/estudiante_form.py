from django import forms
from apps.estudiantes.models import Estudiante


class EstudianteForm(forms.ModelForm):
    class Meta:
        model = Estudiante
        fields = (
            "documento",
            "nombre",
            "fecha_nacimiento",
            "direccion",
            "acudientes",
        )