from django.urls import path

from . import views

# We want to reference routes by their names
app_name = "rentals"

urlpatterns = [
    path("", views.home, name="home"),
    path("yachts/", views.yacht_list, name="yacht_list"),
    # Now our catalogue can be referenced from any Django template using: {% url 'rentals:yacht_list' %}
]