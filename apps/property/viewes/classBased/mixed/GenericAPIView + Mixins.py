from rest_framework import generics, mixins
from .models import Property
from .serializers import PropertySerializer

class PropertyList(mixins.ListModelMixin, mixins.CreateModelMixin, generics.GenericAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertySerializer

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class PropertyDetail(mixins.RetrieveModelMixin, mixins.UpdateModelMixin, mixins.DestroyModelMixin, generics.GenericAPIView):
    queryset = Property.objects.all()
    serializer_class = PropertySerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)




    


# from django.urls import path
# from .views import PropertyList, PropertyDetail

# urlpatterns = [
#     path('properties/', PropertyList.as_view()),
#     path('properties/<int:pk>/', PropertyDetail.as_view()),
# ]


# Pattern: class X(Mixin1, Mixin2, GenericAPIView)
# Mixins first, base last. This order is required.
# Must have queryset + serializer_class
# Must write glue: get calls self.list, post calls self.create, put calls self.update, patch calls self.partial_update, delete calls self.destroy
# Add only mixins you need. If you want only list, add only ListModelMixin.
# URL pattern: Same as APIView, 2 path() lines with .as_view()



# GenericAPIView provides methods and attributes such as:
# Method / attribute	Purpose
# get_queryset()	Returns queryset
# get_object()	Retrieves a single object
# get_serializer()	Creates serializer
# get_serializer_class()	Returns serializer class
# filter_queryset()	Applies configured filters
# paginate_queryset()	Applies pagination
# get_paginated_response()	Returns paginated response
# queryset	Defines the base queryset
# serializer_class	Defines the serializer