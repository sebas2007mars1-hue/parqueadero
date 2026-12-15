from django.db import models
from apps.estudiantes.models import Estudiante


class Moto(models.Model):
    placa = models.CharField(max_length=6, unique=True)
    color = models.CharField(max_length=30)
    marca = models.CharField(max_length=50)
    estudiante = models.ForeignKey(
        Estudiante,
        on_delete=models.CASCADE,
    )

    def __str__(self):
        return f"{self.placa} - {self.estudiante.nombre}"

    class Meta:
        db_table = "tbl_moto"
        verbose_name = "Moto"
        verbose_name_plural = "Motos"