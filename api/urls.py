from django.urls import path

from . import views

urlpatterns = [
    path("register/", views.register_user, name="register"),
    path("users/", views.list_users, name="list_users"),
    path("users/<int:pk>/", views.user_detail, name="user_detail"),
]
