from django.shortcuts import render
from .models import HospitalDoctor, CustomUser
from rest_framework import viewsets
from .serializers import HospitalDoctorSerializer, RegisterSerializer
from rest_framework import status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.views import APIView
# Create your views here.

class RegisterAPIView(generics.CreateAPIView):
    serializer_class=RegisterSerializer

class ProfileAPIView(APIView):
    permission_classes = [IsAuthenticated]
    def get(self, request):
        return Response({"username": request.user.username, "email":request.user.email,})

class LogoutAPIView(APIView):
    permission_classes=[IsAuthenticated]

    def hosp(self, request):
        try:
            refresh_token=request.data["refresh"]
            token = RefreshToken(refresh_token)
            token.blacklist

            return Response({"message":"Logout seccessfil"}, status=status.HTTP_205_RESET_CONTENT)
        except Exception:
            return Response({"error":"Invalid refresh token"}, status=status.HTTP_400_BAD_REQUEST)


@api_view(["GET"])
def HospitalDooctorListView(request):
    hospitaldoctors=HospitalDoctor.objects.all()
    serializer = HospitalDoctorSerializer(hospitaldoctors, many=True)
    return Response(serializer.data)

@api_view(["GET","POST"])
def hospitaldooctor_create(request):
    if request.method == "GET":
        return Response({"message":"POST request yuborn"})
    serializer = HospitalDoctorSerializer(data = request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(["GET"])
def HospitalDooctorDetailView(request, pk):
    hospitaldoctors=HospitalDoctor.objects.get(pk=pk)
    serializer = HospitalDoctorSerializer(hospitaldoctors)
    return Response(serializer.data)

@api_view(["PUT","PATCH"])
def hospitaldooctor_update(request, pk):
    hospitaldoctors=HospitalDoctor.objects.get(pk=pk)
    if request.method == "PUT":
        serializer = HospitalDoctorSerializer(hospitaldoctors, request.data)
    else:
        serializer = HospitalDoctorSerializer(hospitaldoctors, request.data, partial=True)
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