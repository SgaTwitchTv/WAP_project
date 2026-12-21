from django.apps import AppConfig


class RentalsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField' # Here we run that to create the id primary key automatically
    name = 'rentals'
