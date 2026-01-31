from django.urls import path
from . import views

urlpatterns = [
    path('', views.help_list, name='help_list'),
    path('create/', views.create_help, name='create_help'),
]
