from django.db import models

class NeighbourhoodArea(models.Model):
    area_name = models.CharField(max_length=100)
    municipal_region_code = models.CharField(max_length=20)
    ward_number = models.CharField(max_length=10)
    
    def __str__(self):
        return self.area_name

# Create your models here.
