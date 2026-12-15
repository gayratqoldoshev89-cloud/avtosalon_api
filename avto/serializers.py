from rest_framework import serializers
from .models import Avtosalon, Transport


class AvtosalonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Avtosalon
        fields = "__all__"


class TransportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transport
        fields = "__all__"