from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404
from .models import Property
from .serializers import PropertySerializer

@api_view(['GET', 'POST'])
def property_list(request):
    if request.method == 'GET':
        properties = Property.objects.all()
        serializer = PropertySerializer(properties, many=True)
        return Response(serializer.data)

    if request.method == 'POST':
        serializer = PropertySerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(owner=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET', 'PUT', 'PATCH', 'DELETE'])
def property_detail(request, pk):
    prop = get_object_or_404(Property, pk=pk)

    if request.method == 'GET':
        serializer = PropertySerializer(prop)
        return Response(serializer.data)

    if request.method in ['PUT', 'PATCH']:
        # PUT = full update, PATCH = partial update
        partial = request.method == 'PATCH'
        serializer = PropertySerializer(prop, data=request.data, partial=partial)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    if request.method == 'DELETE':
        prop.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
    








#     from django.urls import path
# from . import views

# urlpatterns = [
#     path('properties/', views.property_list),
#     path('properties/<int:pk>/', views.property_detail),
# ]