from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),

    path("create/", views.create, name="create_task"),
    path("update/<int:id>/", views.update, name="update_task"),
    path("delete/<int:id>/", views.delete, name="delete_task"),

    path("register/", views.register_view, name="register_view"),
    path("login/", views.login_view, name="login_view"),
    path("logout/", views.logout_view, name="logout_view"),

    path("profile/", views.profile_view, name="profile_view"),
    path("edit_profile/", views.edit_profile_view, name="edit_profile"),
]