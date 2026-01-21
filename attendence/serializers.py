from rest_framework import serializers
from .models import Attendance



class AttendanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Attendance
        fields = ['id','user_id', 'in_time', 'out_time', 'in_date', 'out_date','latitude_in','longitude_in', 'in_location', 'type_in','type_out','latitude_out','longitude_out','out_location','status','created_at','updated_at']
        extra_kwargs = {
            'user_id': {'required': True},
            'status_data': {'required': True}
        }

