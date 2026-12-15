from rest_framework import generics
from .models import Avtosalon, Transport
from .serializers import AvtosalonSerializer, TransportSerializer


# --- TRANSPORT VIEWS ---

class TransportListApiView(generics.ListAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer


class TransportCreateApiView(generics.CreateAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer


class TransportDetailApiView(generics.RetrieveAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer


class TransportDeleteApiView(generics.DestroyAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer


class TransportEditApiView(generics.UpdateAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer


class TransportMixedApiView(generics.ListCreateAPIView):
    queryset = Transport.objects.all()
    serializer_class = TransportSerializer


# --- AVTOSALON VIEWS ---

class AvtosalonListApiView(generics.ListAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer


class AvtosalonCreateApiView(generics.CreateAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer


class AvtosalonDetailApiView(generics.RetrieveAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer


class AvtosalonDeleteApiView(generics.DestroyAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer


class AvtosalonEditApiView(generics.UpdateAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer


class AvtosalonMixedApiView(generics.ListCreateAPIView):
    queryset = Avtosalon.objects.all()
    serializer_class = AvtosalonSerializer