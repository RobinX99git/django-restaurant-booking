# TableBook — Django Restaurant Booking System (demo)

A full-stack Django web application for a restaurant: public menu pages,
online table booking with a database, a staff admin panel, and a REST API.

## Features
- Menu managed from the Django admin (add dishes, prices, availability)
- Online table booking form with validation and confirmation message
- Bookings stored in the database with pending/confirmed/cancelled status
- Staff admin panel to confirm or cancel bookings and edit the menu
- REST API (Django REST Framework): `GET /api/menu/`, `POST /api/bookings/`

## Run locally
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```
Then open http://127.0.0.1:8000/ (menu + booking) and
http://127.0.0.1:8000/admin/ (staff panel).

## Tests
```bash
python manage.py test
```

Built by Robin Mia (Budapest) — Web Development with Python & Django (Ostad).
