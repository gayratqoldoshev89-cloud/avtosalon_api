from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.shortcuts import get_object_or_404

from .models import Avtosalon, Transport
from .serializers import AvtosalonSerializer, TransportSerializer


# ==================== AVTOSALON ====================

# 1) UPDATE (PUT - to'liq, PATCH - qisman)
class AvtosalonUpdateAPIView(APIView):
    def put(self, request, pk):
        avtosalon = get_object_or_404(Avtosalon, pk=pk)
        serializer = AvtosalonSerializer(avtosalon, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        avtosalon = get_object_or_404(Avtosalon, pk=pk)
        serializer = AvtosalonSerializer(avtosalon, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# 2) DELETE
class AvtosalonDeleteAPIView(APIView):
    def delete(self, request, pk):
        avtosalon = get_object_or_404(Avtosalon, pk=pk)
        avtosalon.delete()
        return Response(
            {"message": "Avtosalon o'chirildi"},
            status=status.HTTP_204_NO_CONTENT
        )


# 3) MIX (GET + PUT + PATCH + DELETE)
class AvtosalonMixAPIView(APIView):
    def get_object(self, pk):
        return get_object_or_404(Avtosalon, pk=pk)

    def get(self, request, pk):
        avtosalon = self.get_object(pk)
        serializer = AvtosalonSerializer(avtosalon)
        return Response(serializer.data)

    def put(self, request, pk):
        avtosalon = self.get_object(pk)
        serializer = AvtosalonSerializer(avtosalon, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def patch(self, request, pk):
        avtosalon = self.get_object(pk)
        serializer = AvtosalonSerializer(avtosalon, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        avtosalon = self.get_object(pk)
        avtosalon.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)


# ==================== TRANSPORT ====================

# 1) UPDATE (PUT - to'liq, PATCH - qisman)
class TransportUpdateAPIView(APIView):
    def put(self, request, pk):
        transport = get_object_or_404(Transport, pk=pk)
        serializer = TransportSerializer(transport, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

    def patch(self, request, pk):
        transport = get_object_or_404(Transport, pk=pk)
        serializer = TransportSerializer(transport, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# 2) DELETE
class TransportDeleteAPIView(APIView):
    def delete(self, request, pk):
        transport = get_object_or_404(Transport, pk=pk)
        transport.delete()
        return Response(
            {"message": "Transport o'chirildi"},
            status=status.HTTP_204_NO_CONTENT
        )


# 3) MIX (GET + PUT + PATCH + DELETE)
class TransportMixAPIView(APIView):
    def get_object(self, pk):
        return get_object_or_404(Transport, pk=pk)

    def get(self, request, pk):
        transport = self.get_object(pk)
        serializer = TransportSerializer(transport)
        return Response(serializer.data)

    def put(self, request, pk):
        transport = self.get_object(pk)
        serializer = TransportSerializer(transport, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def patch(self, request, pk):
        transport = self.get_object(pk)
        serializer = TransportSerializer(transport, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        return Response(serializer.data)

    def delete(self, request, pk):
        transport = self.get_object(pk)
        transport.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)