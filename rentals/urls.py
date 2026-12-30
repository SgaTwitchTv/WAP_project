from django.urls import path

from . import views

# We want to reference routes by their names
app_name = "rentals"

urlpatterns = [
    path("", views.home, name="home"),
]