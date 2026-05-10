from django.urls import path
from . import views

urlpatterns = [
    path('add/<int:id>/', views.add_cart, name="add_cart"),
    path('', views.cart_list, name="cart"),
    path('pay/', views.pay, name="pay"),
]