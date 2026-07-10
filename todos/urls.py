from django.urls import path 
from .import views

urlpatterns = [
    path('', views.home, name='home'),
    # path('about/', views.about, name='about'),
    # path('fine/', views.fine, name='fine'),
    # path('dashboard/', views.dashboard, name='dashboard')
    path('create/', views.create, name='create')
]