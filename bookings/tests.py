from django.test import TestCase
from django.urls import reverse

from .models import Booking, MenuItem


class BookingFlowTests(TestCase):
    def setUp(self):
        MenuItem.objects.create(name="Kacchi Biryani", price_ft=3590, description="Lamb layered with basmati")

    def test_home_shows_menu(self):
        res = self.client.get(reverse("bookings:home"))
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "Kacchi Biryani")

    def test_booking_creates_pending_booking(self):
        res = self.client.post(reverse("bookings:book"), {
            "customer_name": "Test Guest", "phone": "+36 30 000 0000",
            "date": "2026-12-27", "time": "19:00", "guests": 4, "note": "Window seat",
        })
        self.assertEqual(res.status_code, 302)
        booking = Booking.objects.get(customer_name="Test Guest")
        self.assertEqual(booking.status, "pending")

    def test_menu_api(self):
        res = self.client.get("/api/menu/")
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, "Kacchi Biryani")
