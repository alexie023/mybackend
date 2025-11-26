from django.urls import path
from . import views

urlpatterns = [
    path("login/", views.login_view, name="login_html"),
    path("signup/", views.user_create_html, name="signup_html"),
    path("users/", views.users_html, name="users_html"),
    path("users/add/", views.user_create_html, name="user_create_html"),
    path("users/<int:pk>/edit/", views.user_update_html, name="user_update_html"),
    path("users/<int:pk>/delete/", views.user_delete_html, name="user_delete_html"),
    path("logout/", views.logout_view, name="logout_html"),
]
