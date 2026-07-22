from django.shortcuts import render
from .models import HospitalDoctor
from rest_framework import viewsets
from .serializers import HospitalDoctorSerializers
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
# Create your views here.

@api_view(["GET"])
def HospitalDooctorListView(request):
    hospitaldoctors=HospitalDoctor.objects.all()
    serializer = HospitalDoctorSerializers(hospitaldoctors, many=True)
    return Response(serializer.data)

@api_view(["GET","POST"])
def hospitaldooctor_create(request):
    if request.method == "GET":
        return Response({"message":"POST request yuborn"})
    serializer = HospitalDoctorSerializers(data = request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET"])
def HospitalDooctorDetailView(request, pk):
    hospitaldoctors=HospitalDoctor.objects.get(pk=pk)
    serializer = HospitalDoctorSerializers(hospitaldoctors)
    return Response(serializer.data)

@api_view(["PUT","PATCH"])
def hospitaldooctor_update(request, pk):
    hospitaldoctors=HospitalDoctor.objects.get(pk=pk)
    if request.method == "PUT":
        serializer = HospitalDoctorSerializers(hospitaldoctors, request.data)
    else:
        serializer = HospitalDoctorSerializers(hospitaldoctors, request.data, partial=True)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["DELETE"])
def hospitaldooctor_delete(request, pk):
    hospitaldoctors=HospitalDoctor.objects.get(pk=pk)
    hospitaldoctors.delete()

    return Response({"message":"post ochirild"}, status=status.HTTP_204_NO_CONTENT)




# class HospitalDoctorModelViewSet(viewsets.ModelViewSet):
#     queryset=HospitalDoctor.objects.all()
#     serializer_class= HospitalDoctorSerializers