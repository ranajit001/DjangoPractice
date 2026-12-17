from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Property
from .serializers import PropertySerializer

class PropertyList(APIView):
    def get(self, request):
        properties = Property.objects.all()
        serializer = PropertySerializer(properties, many=True)
        return Response(serializer.data)

    def post(self, request):
        serializer = PropertySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(owner=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class PropertyDetail(APIView):
    def get_object(self, pk):
        return get_object_or_404(Property, pk=pk)

    def get(self, request, pk):
        prop = self.get_object(pk)
        serializer = PropertySerializer(prop)
        return Response(serializer.data)

    def put(self, request, pk):
        prop = self.get_object(pk)
        serializer = PropertySerializer(prop, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        prop = self.get_object(pk)
        serializer = PropertySerializer(prop, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def delete(self, request, pk):
        prop = self.get_object(pk)
        prop.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


    





#     from django.urls import path
# from .views import PropertyList, PropertyDetail

# urlpatterns = [
#     path('properties/', PropertyList.as_view()),
#     path('properties/<int:pk>/', PropertyDetail.as_view()),
# ]