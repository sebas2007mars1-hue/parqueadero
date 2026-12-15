from django.db import models


class Estudiante(models.Model):
    documento = models.CharField(max_length=10, unique=True)
    nombre = models.CharField(max_length=100)
    fecha_nacimiento = models.DateField()
    direccion = models.CharField(max_length=100)
    acudientes = models.ManyToManyField("acudientes.Acudiente")

    def __str__(self):
        return f"{self.documento} - {self.nombre}"

    class Meta:
        db_table = "tbl_estudiante"
        verbose_name = "Estudiante"
        verbose_name_plural = "Estudiantes"