from django.shortcuts import render


def lista_motos(request):
    motos = [
        {
            "placa": "ABC123",
            "marca": "Yamaha",
            "modelo": 2023,
            "color": "Negro",
            "soat": True,
        },
        {
            "placa": "XYZ456",
            "marca": "Suzuki",
            "modelo": 2022,
            "color": "Azul",
            "soat": False,
        },
        {
            "placa": "DEF789",
            "marca": "Honda",
            "modelo": 2024,
            "color": "Rojo",
            "soat": True,
        },
    ]

    contexto = {
        "motos": motos,
    }
    return render(request, "motos/motos.html", contexto)
