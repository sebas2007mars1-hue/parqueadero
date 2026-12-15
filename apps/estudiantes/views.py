from django.shortcuts import redirect, render
from .forms import EstudianteForm
from .models import Estudiante


def listar_estudiantes(request):
    estudiantes = Estudiante.objects.all()
    contexto = {"estudiantes": estudiantes}
    return render(request, "estudiantes/estudiantes.html", contexto)


def crear_estudiante(request):
    if request.method == "POST":
        formulario = EstudianteForm(request.POST)
        if formulario.is_valid():
            formulario.save()
            return redirect("listar_estudiantes")
    else:
        formulario = EstudianteForm()

    contexto = {"formulario": formulario}
    return render(request, "estudiantes/estudiante_form.html", contexto)
