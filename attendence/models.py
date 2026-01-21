from django.db import models
import uuid


class Attendance(models.Model):
    user_id = models.CharField(max_length=50)
    in_time = models.CharField(max_length=50)
    out_time = models.CharField(max_length=50)
    in_date = models.CharField(max_length=150, blank=True, null=True)
    out_date = models.CharField(max_length=100, blank=True, null=True)
    latitude_in = models.CharField(max_length=100, blank=True, null=True)
    longitude_in = models.EmailField(unique=True)
    in_location= models.CharField(max_length=255,null=True)  
    type_in = models.CharField(max_length=15 , blank=True, null=True)
    type_out = models.CharField(max_length=255 , blank=True, null=True)
    latitude_out = models.CharField(max_length=10 , blank=True, null=True)
    longitude_out = models.TextField(blank=True, null=True)
    out_location = models.CharField(max_length=100 , blank=True, null=True)
    status = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
     db_table='attendance'


    

