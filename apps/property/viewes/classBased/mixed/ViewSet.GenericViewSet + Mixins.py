from rest_framework import viewsets, mixins
from .models import Property
from .serializers import PropertySerializer

class PropertyViewSet(
    mixins.ListModelMixin,
    mixins.CreateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.UpdateModelMixin,
    mixins.DestroyModelMixin,
    viewsets.GenericViewSet
):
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


# Pattern: class X(Mixin1, Mixin2, GenericViewSet)
# Mixins first, base last
# Must have queryset + serializer_class
# No glue methods. Router directly calls list(), create(), retrieve(), update(), destroy()
# Add only mixins you need. If you remove DestroyModelMixin, DELETE URL will not work.
# URL pattern: Same as ModelViewSet, only 1 router.register() line. Router makes same 6 URLs as above.