from django.urls import path
from .views import products_view, replenish_view

urlpatterns = [
    path("products/", products_view),
    path("replenish/<int:count>/", replenish_view),
]
