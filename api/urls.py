from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import HospitalDoctorModelViewSet

router= DefaultRouter()

router.register("hosptldoktr", HospitalDoctorModelViewSet)

urlpatterns=[
    path("", include(router.urls)),
]