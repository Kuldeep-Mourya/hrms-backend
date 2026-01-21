import os
from uuid import uuid4
from django.conf import settings
from rest_framework.pagination import PageNumberPagination
from django.core.files.storage import default_storage
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework import status
from .serializers import UserSerializer
from .models import Users
from django.core.mail import EmailMessage

@api_view(["GET"])
def list(request):
    try:
        data = Users.objects.all()
        if not data.exists():
            return Response(
                {
                    "status": 400,
                    "message": "Not Found",
                    "success_message": "Not found."
                },
                status=status.HTTP_200_OK
            )
        paginator = DataPagination()
        paginated_loans = paginator.paginate_queryset(data, request)
        serializer = UserSerializer(paginated_loans, many=True)

        headers = {
            'X-Custom-Header': 'YourCustomHeaderValue',
            'Another-Header': 'AnotherHeaderValue'
        }

        return Response(
            {
                "status": 200,
                "message": "Data Found",
                "success_message": "Data retrieved successfully.",
                "data": serializer.data
            },
            status=status.HTTP_200_OK,
            headers=headers
        )
    
    except Exception as e:
        return Response(
            {
                "status": 500,
                "success": False,
                "message": f"An error occurred: {str(e)}"
            },
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )


@api_view(["GET"])
def login(request):
    data = Users.objects.all()
    serializer = UserSerializer(data, many=True)  

    headers = {
        'X-Custom-Header': 'YourCustomHeaderValue',
        'Another-Header': 'AnotherHeaderValue'
    }

    return Response(
        {"success": True, "data": serializer.data},  
        status=status.HTTP_200_OK,  
        headers=headers  
    )

class DataPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100


@api_view(["POST"])
def add(request):
    serializer = UserSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({"message": "Created successfully.", "data": serializer.data}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(["POST"])
def update(request):
    try:
        update_id = request.data.get("id")  
        if not update_id:
            return Response({"error": "ID is required."}, status=status.HTTP_400_BAD_REQUEST)
        data = Users.objects.get(id=update_id)
        serializer = UserSerializer(data, data=request.data, partial=True)  
        if serializer.is_valid():
            print("Valid serializer. Saving...")
            serializer.save()  
            return Response({"message": "Updated successfully.", "data": serializer.data}, status=status.HTTP_200_OK)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    except Users.DoesNotExist:
        return Response({"error": "not found."}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(["POST"])
def delete(request):
    try:
        update_id = request.data.get("id") 
        
        if not update_id:
            return Response({"error": "ID is required."}, status=status.HTTP_400_BAD_REQUEST)
        
        data = Users.objects.get(id=update_id)
        
        data.delete()
        
        return Response({"message": "Deleted successfully."}, status=status.HTTP_200_OK)

    except Users.DoesNotExist:
        return Response({"error": "Not found."}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    



@api_view(["GET"])
def view(request):
    update_id = request.query_params.get("id")  
    
    if not update_id:
        return Response({"error": "ID is required."}, status=status.HTTP_400_BAD_REQUEST)    
    try:
        data = Users.objects.get(id=update_id)        
        serializer = UserSerializer(data)
        
        return Response({"data": serializer.data}, status=status.HTTP_200_OK)
    
    except Users.DoesNotExist:
        return Response({"error": "Not found."}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)


@api_view(["POST"])
def status_data(request):
    try:
        update_id = request.data.get("id")          
        if not update_id:
            return Response({"error": "ID is required."}, status=status.HTTP_400_BAD_REQUEST)
        
        data = Users.objects.get(id=update_id)        
        if data.status == "0":
            data.status = "1"
        elif data.status == "1":
            data.status = "0"
        else:
            return Response({"error": "Invalid status value."}, status=status.HTTP_400_BAD_REQUEST)
        
        data.save()
        
        serializer = UserSerializer(data)        
        return Response({"message": "Updated successfully.", "data": serializer.data}, status=status.HTTP_200_OK)
    
    except Users.DoesNotExist:
        return Response({"error": "Not found."}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    



def user_profile_image_path(filename):
    
    ext = filename.split('.')[-1]  
    new_filename = f"{uuid4().hex}.{ext}"  

    profile_image_folder = 'image' 
    
    directory = os.path.join(settings.MEDIA_ROOT, profile_image_folder)
    os.makedirs(directory, exist_ok=True)  

    return os.path.join(profile_image_folder, new_filename)

@api_view(["POST"])
def profile_image(request):
    try:
        update_id = request.data.get("id")  
        image = request.FILES.get("image")  
        
        if not update_id:
            return Response({"error": "ID is required."}, status=status.HTTP_400_BAD_REQUEST)
        
        if not image:
            return Response({"error": "Image is required."}, status=status.HTTP_400_BAD_REQUEST)

        data = Users.objects.get(id=update_id)
        
        image_path = user_profile_image_path(image.name)
        
        file_path = os.path.join(settings.MEDIA_ROOT, image_path)
        
        with default_storage.open(file_path, 'wb') as f:
            for chunk in image.chunks():
                f.write(chunk)
        
        data.image = image_path
        data.save()

        serializer = UserSerializer(data)
        
        image_url = os.path.join(settings.MEDIA_URL, image_path) 
        
        return Response({
            "message": "Updated successfully.",
            "user_data": serializer.data,
            "image_url": image_url  
        }, status=status.HTTP_200_OK)
    
    except Users.DoesNotExist:
        return Response({"error": "Not found."}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
    



@api_view(["POST"])
def forget_password(request):
    try:
        update_id = request.data.get("id")          
        if not update_id:
            return Response({"error": "ID is required."}, status=status.HTTP_400_BAD_REQUEST)
        
        data = Users.objects.get(id=update_id)        
        if data.status == "0":
            data.status = "1"
        elif data.status == "1":
            data.status = "0"
        else:
            return Response({"error": "Invalid status value."}, status=status.HTTP_400_BAD_REQUEST)
        
        data.save()
        
        serializer = UserSerializer(data)        
        return Response({"message": "Updated successfully.", "data": serializer.data}, status=status.HTTP_200_OK)
    
    except Users.DoesNotExist:
        return Response({"error": "Not found."}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR) 





@api_view(["POST"])
def update_password(request):
    try:
        update_id = request.data.get("id")          
        if not update_id:
            return Response({"error": "ID is required."}, status=status.HTTP_400_BAD_REQUEST)
        
        data = Users.objects.get(id=update_id)        
        if data.status == "0":
            data.status = "1"
        elif data.status == "1":
            data.status = "0"
        else:
            return Response({"error": "Invalid status value."}, status=status.HTTP_400_BAD_REQUEST)
        
        data.save()
        
        serializer = UserSerializer(data)        
        return Response({"message": "Updated successfully.", "data": serializer.data}, status=status.HTTP_200_OK)
    
    except Users.DoesNotExist:
        return Response({"error": "Not found."}, status=status.HTTP_404_NOT_FOUND)
    except Exception as e:
        return Response({"error": str(e)}, status=status.HTTP_500_INTERNAL_SERVER_ERROR) 

