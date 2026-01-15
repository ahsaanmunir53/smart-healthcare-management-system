from django.db import models

class Resource(models.Model):
    RESOURCE_CHOICES = [('bed','Bed'),('icu','ICU'),('ventilator','Ventilator')]
    resource_type = models.CharField(max_length=50, choices=RESOURCE_CHOICES)
    total = models.IntegerField()
    available = models.IntegerField()

    def __str__(self):
        return f"{self.resource_type}: {self.available}/{self.total}"

