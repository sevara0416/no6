from django.shortcuts import render
from .models import HospitalDoctor
from rest_framework import viewsets
from .serializers import HospitalDoctorSerializers
# Create your views here.

class HospitalDoctorModelViewSet(viewsets.ModelViewSet):
    queryset=HospitalDoctor.objects.all()
    serializer_class= HospitalDoctorSerializers