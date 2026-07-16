from django.db import models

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