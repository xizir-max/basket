from django.urls import path
from . import views

urlpatterns = [
 path('', views.index),
 path('catalog/<int:product_id>/', views.product_detail),
 path('cart/add/<int:product_id>/', views.cart_add),
 path('cart/remove/<int:product_id>/', views.cart_remove),
 path('cart/detail/', views.cart_detail, name='cart_detail'),
 path('cart/clear/', views.cart_clear, name='cart_clear'),

]
