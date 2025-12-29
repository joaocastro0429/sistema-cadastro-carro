"""
URL configuration for sistema_cadastro project.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('carros.urls')),
]

