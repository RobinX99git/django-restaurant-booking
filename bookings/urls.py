from django.urls import include, path
from rest_framework.routers import DefaultRouter

from . import views

app_name = "bookings"

router = DefaultRouter()
router.register("menu", views.MenuItemViewSet)
router.register("bookings", views.BookingViewSet)

urlpatterns = [
    path("", views.home, name="home"),
    path("book/", views.book, name="book"),
    path("api/", include(router.urls)),
]
