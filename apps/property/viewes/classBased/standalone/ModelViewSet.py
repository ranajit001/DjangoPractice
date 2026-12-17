from rest_framework import viewsets
from .models import Property
from .serializers import PropertySerializer

class PropertyViewSet(viewsets.ModelViewSet):
    queryset = Property.objects.all()
    serializer_class = PropertySerializer

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)





# from django.urls import path, include
# from rest_framework.routers import DefaultRouter
# from .views import PropertyViewSet

# router = DefaultRouter()
# router.register(r'properties', PropertyViewSet, basename='property')

# urlpatterns = [
#     path('', include(router.urls)),
# ]

# URL	Method	Calls
# /properties/	GET	list()
# /properties/	POST	create()
# /properties/1/	GET	retrieve()
# /properties/1/	PUT	update()
# /properties/1/	PATCH	partial_update()
# /properties/1/	DELETE	destroy()