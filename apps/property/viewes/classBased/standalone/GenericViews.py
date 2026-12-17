from rest_framework import generics
from rest_framework import generics
from .models import Property
from .serializers import PropertySerializer

class PropertyListCreate(generics.ListCreateAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertySerializer

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class PropertyDetail(generics.RetrieveUpdateDestroyAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertySerializer



# from django.urls import path
# from .views import PropertyListCreate, PropertyDetail

# urlpatterns = [
#     path('properties/', PropertyListCreate.as_view()),
#     path('properties/<int:pk>/', PropertyDetail.as_view()),
# ]