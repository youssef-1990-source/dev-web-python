from django.db import models

# Create your models here.
class Personnel(models.Model):
    nom = models.CharField(max_length=30)
    prenom = models.CharField(max_length=30)
    adress = models.CharField(max_length=30)
    cin = models.CharField(max_length=30)
    date = models.DateField()
    def __str__(self):
         return self.nom

