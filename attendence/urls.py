from django.urls import path
from .views import add,update,delete,list,status_data,view
from django.conf.urls.static import static
from django.conf import settings

urlpatterns = [
    path('add/', add, name='add'),
    path('update/',update,name='update'),
    path('delete/',delete,name='delete'),
    path('list/',list,name='list'),
    path('status/',status_data,name='status'),
    path('view/',view,name='view')
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
 
