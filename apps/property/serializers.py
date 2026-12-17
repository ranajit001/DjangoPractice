from rest_framework import serializers
from .models import Property

class PropertySerializer(serializers.ModelSerializer):
    owner_name = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = Property
        fields = ['id', 'title', 'address', 'description', 'price', 'bedrooms', 'owner', 'owner_name', 'created_at']
        read_only_fields = ['id', 'owner', 'created_at']