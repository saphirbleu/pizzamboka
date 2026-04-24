from django.db import models


class Pizza(models.Model):
    nom = models.CharField(max_length=100)
    description = models.CharField(max_length=200)
    prix = models.IntegerField()
    image = models.ImageField(upload_to='pizzas/')

    def __str__(self):
        return self.nom