from django import core
from django.urls import path
from . import views

app_name = "core"

urlpatterns = [
    path("", views.index, name="index"),
    path("contact/", views.contact, name="contacts"),
    path("signup/", views.signup, name="signup"),
]
