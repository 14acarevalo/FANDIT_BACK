# zoo_api/models.py

#Creamos cada dato de la base de datos, especies y zoo en función de lo pedido en los requisitos de la preuba

from django.db import models

class AnimalSpecies(models.Model):
    nombre_vulgar = models.CharField(max_length=255)
    nombre_cientifico = models.CharField(max_length=255, unique=True)
    familia = models.CharField(max_length=255)
    en_peligro_extincion = models.BooleanField(default=False)

    def __str__(self):
        return f"{self.nombre_vulgar} ({self.nombre_cientifico})"

class Zoo(models.Model):
    nombre = models.CharField(max_length=255)
    ciudad = models.CharField(max_length=255)
    pais = models.CharField(max_length=255)
    tamaño_m2 = models.PositiveIntegerField()
    presupuesto_anual = models.DecimalField(max_digits=15, decimal_places=2)
    animales = models.ManyToManyField(AnimalSpecies, related_name='zoos')

    def __str__(self):
        return self.nombre