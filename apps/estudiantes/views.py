from django.shortcuts import render


def lista_estudiantes(request):
    estudiantes = [
        {
            "documento": "100123456",
            "nombre": "Juan Pérez",
            "programa": "ADSO",
            "estado": "Activo",
        },
        {
            "documento": "100234567",
            "nombre": "María López",
            "programa": "Análisis de Datos",
            "estado": "Activo",
        },
        {
            "documento": "100345678",
            "nombre": "Carlos Gómez",
            "programa": "Redes de Datos",
            "estado": "Inactivo",
        },
    ]

    contexto = {
        "estudiantes": estudiantes,
    }
    return render(request, "estudiantes/estudiantes.html", contexto)
