from django.db import models

class Brand(models.Model):
    name = models.CharField(max_length=50, verbose_name="Marka")
    country = models.CharField(max_length=50, verbose_name="Kraj pochodzenia")

    def __str__(self):
        return self.name

class Car(models.Model):
    brand = models.ForeignKey(Brand, on_delete=models.CASCADE, verbose_name="Marka")
    model_name = models.CharField(max_length=50, verbose_name="Model")
    year = models.IntegerField(verbose_name="Rok produkcji")

    def __str__(self):
        return f"{self.brand.name} {self.model_name} ({self.year})"
