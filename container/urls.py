from django.urls import path
from .views import container_view

urlpatterns = [
    path("container/", container_view, name="container"),
]
