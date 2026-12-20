from django.urls import path
from .views import (
    AvtosalonUpdateAPIView, AvtosalonDeleteAPIView, AvtosalonMixAPIView,
    TransportUpdateAPIView, TransportDeleteAPIView, TransportMixAPIView,
)

urlpatterns = [
    # Avtosalon
    path('avtosalon/<int:pk>/update/', AvtosalonUpdateAPIView.as_view()),
    path('avtosalon/<int:pk>/delete/', AvtosalonDeleteAPIView.as_view()),
    path('avtosalon/<int:pk>/', AvtosalonMixAPIView.as_view()),

    # Transport
    path('transport/<int:pk>/update/', TransportUpdateAPIView.as_view()),
    path('transport/<int:pk>/delete/', TransportDeleteAPIView.as_view()),
    path('transport/<int:pk>/', TransportMixAPIView.as_view()),
]