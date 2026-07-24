from django.urls import path
from .views import HospitalDooctorListView,hospitaldooctor_create,HospitalDooctorDetailView,hospitaldooctor_update,hospitaldooctor_delete,RegisterAPIView,ProfileAPIView,LogoutAPIView
from rest_framework_simplejwt.views import(TokenObtainPairView, TokenRefreshView)


urlpatterns=[
    path("hospdoctors/", HospitalDooctorListView),
    path("hospdoctors/create/", hospitaldooctor_create),
    path("hospdoctors/<int:pk>", HospitalDooctorDetailView),
    path("hospdoctors/update/<int:pk>", hospitaldooctor_update),
    path("hospdoctors/delete/<int:pk>", hospitaldooctor_delete),
    path("register/", RegisterAPIView.as_view()),
    path("profile/", ProfileAPIView.as_view()),
    path("login/", TokenObtainPairView.as_view()),
    path("logout/", LogoutAPIView.as_view()),
    path("refresh/", TokenRefreshView.as_view()),
]


