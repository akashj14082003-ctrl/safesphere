from django.urls import path
from . import views

urlpatterns = [
    path('mental-health/', views.mental_health, name='mental_health'),
]
