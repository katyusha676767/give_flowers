"""
URL configuration for give_women_flowers project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from store import views 
from django.conf import settings
from django.conf.urls.static import static
from django.shortcuts import render
from django.contrib.auth import views as auth_views
from store.admin_views import sales_dashboard

urlpatterns = [
    path('admin/sales-dashboard/', sales_dashboard),
    path('admin/', admin.site.urls),
    path('', views.bouquets, name='home'),  # Главная
    path('bouquets/', views.bouquets, name='bouquets'),  # Страница с букетами
    path('about/', lambda request: render(request, 'store/about.html'), name='about'),
    path('cart/', lambda request: render(request, 'store/cart.html'), name='cart'),
    path('bouquet_card/', lambda request: render(request, 'store/bouquet_card.html'), name='bouquet_card'),
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='store/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('', include('store.urls')), 
]


urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
