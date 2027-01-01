from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from decimal import Decimal

# Here we design our database models' classes and declare their fields

class Marina(models.Model):
    name = models.CharField(max_length=100)
    city = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    address = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.name} ({self.city})"

class Yacht(models.Model):
    class YachtType(models.TextChoices):
        SAILING = "sailing", "Sailing yacht"
        MOTOR = "motor", "Motor yacht"
        CATAMARAN = "catamaran", "Catamaran"

    name = models.CharField(max_length=100)
    manufacturer = models.CharField(max_length=100) # We use choices because without predefined choices, an administrator could enter inconsistent values like "Sailing yacht" and "Sailing Yacht"
    model = models.CharField(max_length=100)

    yacht_type = models.CharField(max_length=20, choices=YachtType.choices, blank=True,)

    production_year = models.PositiveIntegerField(validators=[MinValueValidator(1800)])
    capacity = models.PositiveIntegerField(validators=[MinValueValidator(1)])

    length = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))], null=True, blank=True, help_text="Overall yacht length in metres.",)

    cabins = models.PositiveSmallIntegerField(null=True, blank=True,)

    bathrooms = models.PositiveSmallIntegerField(null=True, blank=True,)

    daily_price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))])

    description = models.TextField()
    image = models.ImageField(upload_to="yachts/", blank=True,)

    is_active = models.BooleanField(default=True)

    # A foreign key handled here by ForeignKey definition, and creates one-to-many relationship
    marina = models.ForeignKey(Marina, on_delete=models.PROTECT, related_name="yachts")

    def __str__(self):
        return f"{self.name} - {self.manufacturer} {self.model}"

class Booking(models.Model):

    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        CONFIRMED = "confirmed", "Confirmed"
        CANCELLED = "cancelled", "Cancelled"
        COMPLETED = "completed", "Completed"

    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="bookings")
    yacht = models.ForeignKey(Yacht, on_delete=models.PROTECT, related_name="bookings")

    start_date = models.DateField()
    end_date = models.DateField()

    passengers = models.PositiveIntegerField(validators=[MinValueValidator(1)])
    total_price = models.DecimalField(max_digits=12, decimal_places=2, validators=[MinValueValidator(Decimal("0.01"))])

    status = models.CharField(max_length=20, choices=Status.choices, default=Status.PENDING)

    special_requests = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.yacht.name} | {self.user} | {self.start_date}"

