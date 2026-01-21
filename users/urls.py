from django.urls import path
from .views import list,add,login,update,view,delete,profile_image   ,update_password,status_data
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('add/', add, name='add'),
    path("login/", login, name="login"),    
    path('view/', view, name='view'),
    path('update/profile/', update, name='update'),        
    path('delete/', delete, name='delete'),
    path('status/', status_data, name='status_data'),
    path('update/profile/image/', profile_image, name='profile_image'),
    path('update/password/', update_password, name='profile_image'),
    path('list/', list, name='list'),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
 
