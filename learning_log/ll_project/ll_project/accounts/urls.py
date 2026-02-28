"""defines url patterns for users"""
from django.urls import path, include

app_name = 'accounts'
urlpatterns = [
    # default django auth urls  
    path('', include('django.contrib.auth.urls')),
]