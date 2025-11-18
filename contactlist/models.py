# contactlist/models.py
from django.db import models

class Contact(models.Model):
    name = models.CharField(max_length=100)
    specialization = models.CharField(max_length=100)  # e.g., Surgeon, Dentist
    city = models.CharField(max_length=100)
    hospital = models.CharField(max_length=150)
    phone = models.CharField(max_length=20)
    fee = models.DecimalField(max_digits=8, decimal_places=2)
    rating = models.DecimalField(max_digits=3, decimal_places=2)  # e.g., 4.5/5.0

    def __str__(self):
        return f"{self.name} - {self.specialization}"
