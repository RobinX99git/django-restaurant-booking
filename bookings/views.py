from django.contrib import messages
from django.shortcuts import redirect, render
from rest_framework import viewsets

from .forms import BookingForm
from .models import Booking, MenuItem
from .serializers import BookingSerializer, MenuItemSerializer


def home(request):
    menu = MenuItem.objects.filter(is_available=True)
    return render(request, "bookings/home.html", {"menu": menu})


def book(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            booking = form.save()
            messages.success(
                request,
                f"Thanks {booking.customer_name}! Your table for {booking.guests} on "
                f"{booking.date} at {booking.time} is requested. We will confirm by phone.",
            )
            return redirect("bookings:home")
    else:
        form = BookingForm()
    return render(request, "bookings/book.html", {"form": form})


class MenuItemViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = MenuItem.objects.filter(is_available=True)
    serializer_class = MenuItemSerializer


class BookingViewSet(viewsets.ModelViewSet):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
