from django.shortcuts import render


def lista_acudientes(request):
    acudientes = [
        {
            "cedula": "12345678",
            "nombre": "Ana García",
            "telefono": "3104567890",
            "correo": "ana.garcia@gmail.com",
            "parentesco": "Madre",
        },
        {
            "cedula": "23456789",
            "nombre": "Carlos López",
            "telefono": "3111234567",
            "correo": "carlos.lopez@gmail.com",
            "parentesco": "Padre",
        },
        {
            "cedula": "34567890",
            "nombre": "Martha Gómez",
            "telefono": "3129876543",
            "correo": "martha.gomez@gmail.com",
            "parentesco": "Tía",
        },
    ]

    contexto = {
        "acudientes": acudientes,
    }
    return render(request, "acudientes/acudientes.html", contexto)
