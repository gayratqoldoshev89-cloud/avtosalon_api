from django.urls import path
from .views import (
    TransportListApiView,
    TransportCreateApiView,
    TransportDetailApiView,
    TransportDeleteApiView,
    TransportEditApiView,
    TransportMixedApiView,
    AvtosalonListApiView,
    AvtosalonCreateApiView,
    AvtosalonDetailApiView,
    AvtosalonDeleteApiView,
    AvtosalonEditApiView,
    AvtosalonMixedApiView,
)

urlpatterns = [
    path("transport/list/", TransportListApiView.as_view()),
    path("transport/create/", TransportCreateApiView.as_view()),
    path("transport/<int:pk>/detail/", TransportDetailApiView.as_view()),
    path("transport/<int:pk>/delete/", TransportDeleteApiView.as_view()),
    path("transport/<int:pk>/edit/", TransportEditApiView.as_view()),
    path("transport/mixed/", TransportMixedApiView.as_view()),

    path("avtosalon/list/", AvtosalonListApiView.as_view()),
    path("avtosalon/create/", AvtosalonCreateApiView.as_view()),
    path("avtosalon/<int:pk>/detail/", AvtosalonDetailApiView.as_view()),
    path("avtosalon/<int:pk>/delete/", AvtosalonDeleteApiView.as_view()),
    path("avtosalon/<int:pk>/edit/", AvtosalonEditApiView.as_view()),
    path("avtosalon/mixed/", AvtosalonMixedApiView.as_view()),
]