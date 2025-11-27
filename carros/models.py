from django.db import models

class Carro(models.Model):
    marca = models.CharField('Marca', max_length=50)
    modelo = models.CharField('Modelo', max_length=50)
    ano = models.PositiveIntegerField('Ano')

    def __str__(self):
        return f"{self.marca} {self.modelo} ({self.ano})"

