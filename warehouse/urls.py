from django.urls import path
from .views import products_view, replenish_view

urlpatterns = [
    path("products/", products_view, name="products"),
    path("replenish/<int:count>/", replenish_view, name="replenish"),
]
