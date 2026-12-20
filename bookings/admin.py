from django.contrib import admin

from .models import Booking, MenuItem


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ["name", "price_ft", "is_available"]
    list_filter = ["is_available"]
    search_fields = ["name"]


@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    list_display = ["customer_name", "date", "time", "guests", "status", "phone"]
    list_filter = ["status", "date"]
    search_fields = ["customer_name", "phone"]
