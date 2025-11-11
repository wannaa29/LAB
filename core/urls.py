from django.urls import path
from . import views


urlpatterns = [
    path("", views.base_view, name="base_view"),
    path("register/", views.register_user, name="register-user"),
    path("list-user/", views.list_user, name="list-user"),
]
