from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('donors/', views.dashboard, name='dashboard'),
    path('register/', views.register, name='register'),
    path('request/', views.request_blood, name='request_blood'),
    path('stock/', views.stock, name='stock'),
]