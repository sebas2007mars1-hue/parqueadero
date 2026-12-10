
from django.db import models


class Acudiente(models.Model):

    cedula = models.CharField(max_length=10, unique=True)
    nombre = models.CharField(max_length=100)
    tipo = models.CharField(max_length=20)
    celular = models.CharField(max_length=10)
    direccion = models.CharField(max_length=100)
    correo = models.EmailField()

    def __str__(self):
        return self.nombre

    class Meta:
        db_table = 'tbl_acudiente'
        verbose_name = 'Acudiente'
        verbose_name_plural = 'Acudientes'
