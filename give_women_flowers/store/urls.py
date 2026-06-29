from django.urls import path
from django.shortcuts import render, redirect
from django.contrib.auth import views as auth_views
from django.contrib import admin
from .admin_views import sales_dashboard    
from . import views
from .views import bouquet_card, add_review

urlpatterns = [
    path('admin/sales-dashboard/', sales_dashboard, name='sales_dashboard'),
    path('admin/', admin.site.urls),
    path('', views.bouquets, name='home'),
    path('bouquets/', views.bouquets, name='bouquets'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='store/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('cart/', views.cart_view, name='cart'),
    path('cart/api/', views.cart_api, name='cart_api'),
    path('bouquet/<int:bouquet_id>/', bouquet_card, name='bouquet_card'),
    path('add-review/', add_review, name='add_review'),
    path('checkout/', views.checkout_view, name='checkout'),
    path('order-success/', lambda r: render(r, 'store/order_success.html'), name='order_success'),
]
