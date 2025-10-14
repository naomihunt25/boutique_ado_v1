# home/urls.py
from django.urls import path
from .templates.home import views

urlpatterns = [
    path('', views.index, name='home'),
]
