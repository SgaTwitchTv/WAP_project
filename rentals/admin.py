from django.contrib import admin

from .models import Marina, Yacht, Booking

# Here we register our models

@admin.register(Marina)
class MarinaAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "city", "country", "address")
    search_fields = ("name", "city", "country")
    list_filter = ("country", "city")
    ordering = ("name",)
    list_display_links = ("id", "name")

@admin.register(Yacht)
class YachtAdmin(admin.ModelAdmin):
    list_display = ("id", "name", "manufacturer", "model", "yacht_type", "production_year", "capacity", "length", "daily_price", "is_active", "marina",)

    search_fields = ("name", "manufacturer", "model")

    list_filter = ("yacht_type", "manufacturer", "marina", "is_active",)

    ordering = ("name",)
    list_display_links = ("id", "name")
    fieldsets = (
        ("Identification", {"fields": ("name", "manufacturer", "model", "yacht_type", "production_year",)}),

        ("Technical specifications", {"fields": ("length", "capacity", "cabins", "bathrooms",)}),

        ("Pricing and location", {"fields": ("daily_price", "marina", "is_active",)}),

        ("Presentation", {"fields": ("description", "image",)}),
    )

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ("id", "user", "yacht", "start_date", "end_date", "passengers", "total_price", "status", "special_requests", "created_at")
    search_fields = ("user__username", "yacht__name")
    list_filter = ("status", "yacht", "start_date")
    ordering = ("-created_at",)
    list_display_links = ("id", "yacht")