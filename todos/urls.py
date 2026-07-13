from django.urls import path 
from .import views

urlpatterns = [
    path('', views.home, name='home'),
    # path('about/', views.about, name='about'),
    # path('fine/', views.fine, name='fine'),
    # path('dashboard/', views.dashboard, name='dashboard')
    path('', views.home, name='home'),
    path('create/', views.create_task, name='create_task'),
    path("view/<int:pk>/", views.view_task, name="view_task"),
    path("update/<int:pk>/", views.update_task, name="update_task"),
    path("delete/<int:pk>/", views.delete_task, name="delete_task"),
    
]

