from django.urls import path
from .views import HospitalDooctorListView,hospitaldooctor_create,HospitalDooctorDetailView,hospitaldooctor_update,hospitaldooctor_delete


urlpatterns=[
    path("hospdoctors/", HospitalDooctorListView),
    path("hospdoctors/create/", hospitaldooctor_create),
    path("hospdoctors/<int:pk>", HospitalDooctorDetailView),
    path("hospdoctors/update/<int:pk>", hospitaldooctor_update),
    path("hospdoctors/delete/<int:pk>", hospitaldooctor_delete),
]


