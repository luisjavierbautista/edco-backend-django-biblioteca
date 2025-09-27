# Create your models here.
from django.db import models

class User(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    registration_date = models.DateTimeField(auto_now_add=True)
    age = models.IntegerField(default=18)
    active = models.BooleanField(default=True)
    
    def __str__(self):
        return f"{self.name} ({self.email})"

    class Meta:
        verbose_name_plural = "Usuarios"

class Address(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    address = models.CharField(max_length=200)
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    zip_code = models.CharField(max_length=10)
    
    def __str__(self):
        return f"{self.user.name} ({self.user.email})"