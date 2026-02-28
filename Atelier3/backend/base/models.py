from django.db import models
from django import forms 

class Produsct(models.Model):
     name=models.Charfield(max_length=100)
     description=models.Textfield()
     brand=models.Charfield(max_length=100)
     price=models.Charfield()
     countInStock=models.Intergerfied()
     image=models.ImageField(upload_to ="image/")
      
     def _str_(self):
       return self.name
     