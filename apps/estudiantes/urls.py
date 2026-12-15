from django.urls import path
from .views import crear_estudiante, listar_estudiantes

urlpatterns = [
    path("", listar_estudiantes, name="listar_estudiantes"),
    path("crear/", crear_estudiante, name="crear_estudiante"),
]
