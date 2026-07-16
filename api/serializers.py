from rest_framework.serializers import ModelSerializer
from .models import HospitalDoctor

class HospitalDoctorSerializers(ModelSerializer):
    class Meta:
        model= HospitalDoctor
        fields=["id","full_name","tajtiba","phone","created_at"]
        read_only_fields= ["id","created_at"]