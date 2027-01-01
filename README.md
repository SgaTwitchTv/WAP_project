# Navora — Yacht rental

Navora is a Django application for a single charter company. Visitors can browse the fleet and search by marina, dates, guests, yacht type, budget and cabin count. Staff manage yachts, marinas and bookings through Django admin. Searching does not reserve a yacht.

## Local setup

These commands use PowerShell from the repository root on a fresh checkout. Development was tested with Python 3.14.4 and SQLite.

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
Copy-Item .env.example .env
.\.venv\Scripts\python.exe -c "import secrets; print(secrets.token_urlsafe(50))"
```

In the new `.env`, replace the placeholder value for `SECRET_KEY` with the generated string. Keep this file private. The example uses development settings.

```powershell
.\.venv\Scripts\python.exe manage.py migrate
.\.venv\Scripts\python.exe manage.py test
```

## Demo fleet

Run this optional step once with a fresh database and media directory. Loading the fixture again can overwrite records with matching IDs. The four demo images are AI-generated illustrations.

```powershell
New-Item -ItemType Directory -Path media
Copy-Item -Recurse demo_media/yachts -Destination media/
.\.venv\Scripts\python.exe manage.py loaddata fleet
```

Start the development server with `.\.venv\Scripts\python.exe manage.py runserver`. Open the [homepage](http://127.0.0.1:8000/) or [catalogue](http://127.0.0.1:8000/yachts/). To try the demo, select Marina Kaštela and eight guests. Only Shadow of the wind should match.

For staff access, run `.\.venv\Scripts\python.exe manage.py createsuperuser` and sign in at [admin](http://127.0.0.1:8000/admin/).

See the [development log and AI assistance notes](docs/README.md) and [catalogue guide](docs/05-catalogue.md) for the design decisions, data sources and tests.
