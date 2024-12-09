from django.conf import settings
from django.urls import path
from django.conf.urls.static import static
from . import views

app_name = "item"

urlpatterns = [
    path("<int:pk>/", views.detail, name="detail"),
]