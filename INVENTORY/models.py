from django.db import models

# Create your models here.

class contactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()

    def __str__(self):
        return f"Message from {self.name} <{self.email}>"
    
from django.contrib.auth.models import User

class CarBooking(models.Model):
    
    name = models.CharField(max_length=100)
    email = models.EmailField()
    contact = models.CharField(max_length=15)
    pickuplocation = models.CharField(max_length=100)
    destinationlocation = models.CharField(max_length=100)
    time = models.TimeField()
    date = models.DateField()
    class Meta:
        db_table = 'CarBooking'
class payt(models.Model):
    Card=models.CharField(max_length=100)
    Expiry=models.CharField(max_length=100)
    CVV=models.CharField(max_length=100)
    Nameoncard=models.CharField(max_length=100)
    class Meta:
        db_table='payt'
    
    
    
    
