import os
from uuid import uuid4
from django.conf import settings
from rest_framework.pagination import PageNumberPagination
from django.core.files.storage import default_storage
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .serializers import AttendanceSerializer
from .models import Attendance
from django.core.mail import EmailMessage

@api_view(["POST"])
def add(request):
    try:
        user_id = request.data.get("id")
        in_time=request.data.get("in_time")
        out_time=request.data.get("out_time")
        in_date=request.data.get("in_time")
        out_date=request.data.get("out_time")
        latitude_in=request.data.get("latitude_in")
        longitude_in=request.data.get("longitude_in")
        in_location=request.data.get("in_location")
        type_in=request.data.get("type_in")
        type_out=request.data.get("type_out")
        latitude_out=request.data.get("latitude_out")
        longitude_out=request.data.get("longitude_out")
        out_location=request.data.get("out_location")
        status_data=request.data.get("status")
        
        if not user_id or status_data is None:
            return Response(
                {
                    "status": 400,
                    "success": False,
                    "message": "user_id and status are required"
                },
                status=status.HTTP_200_OK
            )

        
        if Attendance.objects.filter(status=status_data).exists():
            return Response(
                {
                    "status": 400,
                    "success": False,
                    "message": "Additional room already exists"
                },
                status=status.HTTP_200_OK
            )

        a_attendence= Attendance.objects.create(
        user_id = user_id,
        in_time=in_time,
        out_time=out_time,
        in_date=in_date,
        out_date=out_date,
        latitude_in=latitude_in,
        longitude_in=longitude_in,
        in_location=in_location,
        type_in=type_in,
        type_out=type_out,
        latitude_out=latitude_out,
        longitude_out=longitude_out,
        out_location=out_location,
        status=status_data
        )

        return Response(
            {
                "status": 201,
                "success": True,
                "message": "Additional room added successfully",
                "data": AttendanceSerializer(a_attendence).data
            },
            status=status.HTTP_201_CREATED
        )

    except Exception as e:
        return Response(
            {
                "status": 500,
                "success": False,
                "message": "Something went wrong",
                "error": str(e)
            },
            status=status.HTTP_200_OK
        )
        
@api_view(["PUT"])
def update(request):
    try:
        type_id = request.data.get("id")
        if not type_id:
            return Response(
                {"success": False, "message": "id is required"},
                status=status.HTTP_200_OK
            )

        try:
            a_attendence_obj = Attendance.objects.get(id=type_id)
        except Attendance.DoesNotExist:
            return Response(
                {"success": False, "message": "Attendance not found"},
                status=status.HTTP_200_OK
            )
        user_id = request.data.get("id")
        status_data = request.data.get("status")
        in_time=request.data.get("in_time")
        out_time=request.data.get("out_time")
        in_date=request.data.get("in_date")
        out_date=request.data.get("out_date")
        latitude_in=request.data.get("latitude_in")
        longitude_in=request.data.get("longitude_in")
        in_location=request.data.get("in_location")
        out_location=request.data.get("out_location")
        latitude_out=request.data.get("latitude_out")
        longitude_out=request.data.get("longitude_out")
        type_in=request.data.get("type_in")
        type_out=request.data.get("type_out")
     

        if not user_id or not status_data:
            return Response(
                {"success": False, "message": "user_id and status are required"},
                status=status.HTTP_200_OK
            )

        # Update fields
        a_attendence_obj.user_id = user_id
        a_attendence_obj.status = status_data
        a_attendence_obj.in_time=in_time
        a_attendence_obj.out_time=out_time
        a_attendence_obj.in_date=in_date
        a_attendence_obj.out_date=out_date
        a_attendence_obj.latitude_in=latitude_in
        a_attendence_obj.longitude_in=longitude_in
        a_attendence_obj.in_location=in_location
        a_attendence_obj.out_location=out_location
        a_attendence_obj.latitude_out=latitude_out
        a_attendence_obj.longitude_out=longitude_out
        a_attendence_obj.type_in=type_in
        a_attendence_obj.type_out=type_out
       

        a_attendence_obj.save()

        return Response(
            {
                "success": True,
                "message": "Attendance updated successfully",
                "data": AttendanceSerializer(a_attendence_obj).data
            },
            status=status.HTTP_200_OK
        )

    except Exception as e:
        return Response(
            {"success": False, "message": str(e)},
            status=status.HTTP_200_OK
        )

@api_view(["POST"])
def delete(request):
    try:
        update_id = request.data.get("id") 
        
        if not update_id:
            return Response({"error": "ID is required."}, status=status.HTTP_200_OK)
        
        data = Attendance.objects.get(id=update_id)
        
        data.delete()
        
        return Response({"message": "Deleted successfully."}, status=status.HTTP_200_OK)

    except Attendance.DoesNotExist:
        return Response({"error": " id Not found."}, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    
        
@api_view(["GET"])
def list(request):
    try:
        data = Attendance.objects.all().order_by('-id')
        if not data.exists():
            return Response(
                {
                    "status": 400,
                    "message": "Not Found",
                    "success_message": "Not admin users  found."
                },
                status=status.HTTP_200_OK 
            )

        paginator = PageNumberPagination()
        paginator.page_size = 10
        paginated_data = paginator.paginate_queryset(data, request)

        serializer = AttendanceSerializer(paginated_data, many=True)


        return paginator.get_paginated_response({
            "status": 200,
            "message": "Data Found",
            "success_message": "Data user list retrieved successfully.",
            "data": serializer.data
         })
    
    except Exception as e:
        return Response(
            {
                "status": 400,
                "success": "Data not found",
                "message": "Data user list not retrieved.",
                "error": str(e)
            },
            status=status.HTTP_200_OK)
        


@api_view(["POST"])
def status_data(request):
    try:
        id = request.data.get("id")          
        if not id:
           return Response(
                {
                    "status": 400,
                    "message": " Id Not Found",
                    "success_message": "Id NOT FOUND."
                },
                status=status.HTTP_200_OK 
            )

        
        data = Attendance.objects.get(id=id)        
        if data.status == 0:
            data.status = 1
        elif data.status == 1:
            data.status = 0
        else:
          return Response(
                {
                    "status": 400,
                    "message": " id Not Found",
                    "success_message": "id not found"
                },
                status=status.HTTP_200_OK 
            )

        
        data.save()
        
        serializer = AttendanceSerializer(data)  
        
        return Response(
                {
                    "status": 200,
                    "message": "updateD successfully",
                    "success_message": "update successfully",
                    "data": serializer.data
    
                },
                status=status.HTTP_200_OK )
      
    except Attendance.DoesNotExist:
        return Response({"error": "Not found."}, status=status.HTTP_200_OK)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_200_OK)
    
    
@api_view(["GET"])
def view(request):
    user_id = request.query_params.get("id")

    if not user_id:
        return Response(
            {
                "status": 400,
                "message": "User Id Required",
                "success_message": "Please provide a user id"
            },
            status=status.HTTP_200_OK
        )

    try:
        user = Attendance.objects.get(id=user_id)
    except Attendance.DoesNotExist:
        return Response(
            {
                "status": 404,
                "message": "User not found",
                "success_message": "No user found with given id"
            },
            status=status.HTTP_200_OK
        )

    serializer = AttendanceSerializer(user)

    return Response(
        {
            "status": 200,
            "message": "User Found",
            "success_message": "User found successfully",
            "data": serializer.data
        },
        status=status.HTTP_200_OK)

 

    
