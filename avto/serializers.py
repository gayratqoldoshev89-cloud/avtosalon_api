from rest_framework import serializers
from .models import Avtosalon, Transport


class AvtosalonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Avtosalon
        fields = ['id', 'nomi', 'manzil', 'telefon']


class TransportSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transport
        fields = ['id', 'avtosalon', 'rusumi', 'rangi', 'narxi', 'yili']