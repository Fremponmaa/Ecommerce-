from . import views
from django.urls import path

urlpatterns = [
    path('', views.home, name = 'home'),
    path('product/<int:pk>/', views.product_detail, name = 'product_detail'),
    path('cart/', views.cart, name = 'cart'), 
    path('add_to_cart/<int:pk>/', views.add_to_cart, name = 'add_to_cart'), 
]
