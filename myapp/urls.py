from django.urls import path
from . import views

urlpatterns = [
    path("hello", views.hello, name="hello"),
    path("users", views.get_users, name="get_users"),
]
