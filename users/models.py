from django.db import models
import uuid


class Users(models.Model):
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True) 
    user_type = models.CharField(max_length=50)
    account_type = models.CharField(max_length=50)
    register_type = models.CharField(max_length=50)
    username = models.CharField(max_length=150, blank=True, null=True)
    first_name = models.CharField(max_length=100, blank=True, null=True)
    last_name = models.CharField(max_length=100, blank=True, null=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255,null=True)  
    mobile = models.CharField(max_length=15 , blank=True, null=True)
    dob = models.CharField(max_length=255 , blank=True, null=True)
    gender = models.CharField(max_length=10 , blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    city = models.CharField(max_length=100 , blank=True, null=True)
    state = models.CharField(max_length=100 , blank=True, null=True)
    pin_code = models.CharField(max_length=10 , blank=True, null=True)
    ip = models.CharField(max_length=10 , blank=True, null=True)
    device_id = models.CharField(max_length=255 , blank=True, null=True)
    lat = models.CharField(max_length=10 , blank=True, null=True)
    lng = models.CharField(max_length=10 , blank=True, null=True)
    fcm_token = models.CharField(max_length=255, blank=True, null=True)
    login_token = models.CharField(max_length=255, blank=True, null=True)
    fcm_token = models.CharField(max_length=255, blank=True, null=True)
    image = models.CharField(max_length=100, blank=True, null=True)
    status = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.email


    

