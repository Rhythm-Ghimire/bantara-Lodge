# Bantara Jungle Lodge (demo)

A demo website where guests can explore a jungle lodge in Chitwan, Nepal, and book rooms, safaris and food online.

## Features
- Home, Rooms, Safari packages, Dining, Gallery and Contact pages
- Add rooms, safaris and dishes to one booking
- Summary page with total price and item removal
- Dummy payment and booking confirmation
- Clickable phone and email links
- Jungle theme with a responsive layout

## Tech stack
Django, Tailwind CSS (CDN, needs internet), SQLite

## How to run
```bash
python -m venv venv
venv\Scripts\activate        # macOS/Linux: source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations lodge
python manage.py migrate
python manage.py runserver
```
Open http://127.0.0.1:8000

## Open on a phone (same Wi-Fi)
1. In `config/settings.py`, temporarily set `ALLOWED_HOSTS = ["*"]`.
2. Run `python manage.py runserver 0.0.0.0:8000`.
3. Find the laptop's IPv4 address with `ipconfig`.
4. On the phone, open `http://<that-address>:8000`.
5. Afterwards, set `ALLOWED_HOSTS` back to `[]`.

## Project structure
- `config/`: settings and main URLs
- `lodge/`: models, forms, views and sample data (`data.py`)
- `templates/`: HTML pages
- `static/images/`: photos

## Demo limitations
- Rooms, rates, menu and contact details are samples.
- Payment is a dummy button; no money is taken.
- Room availability is not checked, so double bookings are possible.
- Not configured for production use.
