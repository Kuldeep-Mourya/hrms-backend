from rest_framework import serializers
from .models import Users



class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = Users
        fields = ['id','user_type', 'account_type', 'register_type', 'email', 'mobile','status','username', 'first_name', 'last_name','created_at','image']
        extra_kwargs = {
            'username': {'required': True},
            'email': {'required': True},
            'password': {'required': True} 
        }

