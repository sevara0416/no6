from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils.text import slugify

class CustomUser(AbstractUser):
    name=models.CharField(max_length=50, blank=False, null=False)
    age=models.PositiveIntegerField(blank=True, default=18)
    phone_number=models.CharField(max_length=20, blank=False)

# Create your models here.
class HospitalDoctor(models.Model):
    full_name=models.CharField(max_length=100, blank=False, null=False)
    tajtiba=models.PositiveIntegerField(blank=True, default=0)
    phone=models.CharField(max_length=20)
    created_at=models.DateTimeField(auto_now_add=True)
    created_date=models.DateField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.full_name
