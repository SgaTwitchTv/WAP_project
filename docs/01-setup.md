# Stage 1 — How the project starts

[Progress log](README.md) · [Database design](02-database.md)

The Django **project** holds settings shared across the site. The **app** groups the code for a feature. Here, `config` is the project package and `rentals` is the app that will handle yachts and bookings.

```mermaid
flowchart TD
    A["manage.py"] --> B["config/settings.py"]
    C["Local .env"] -->|python-dotenv| B
    B --> D["Installed apps"]
    D --> E["rentals"]
    D --> F["Django REST Framework"]
    B --> G["SQLite database configuration"]
```

## Where to look

| File | Role |
| --- | --- |
| [manage.py](../manage.py) | Runs Django commands such as `check`, `runserver` and `migrate`. |
| [config/settings.py](../config/settings.py) | Loads configuration and registers the apps. |
| [config/urls.py](../config/urls.py) | Routes incoming requests. The rental pages are still planned. |
| [rentals/apps.py](../rentals/apps.py) | Defines the app name and default type of automatically generated primary keys. |
| [requirements.txt](../requirements.txt) | Records the Python package versions used for development. |

## Local configuration

The repository includes [.env.example](../.env.example) as a template. Each developer keeps their own values in an ignored `.env` beside `manage.py`. Never paste the real key into documentation.

- `SECRET_KEY` lets Django sign data and verify signatures.
- `DEBUG` controls detailed development errors. Settings compare the string with `true` because even the string `"False"` is truthy in Python.
- `DB_ENGINE` selects the SQLite backend. `DB_NAME` gives the filename relative to the project root.

## Verify the existing setup

From the project root with the virtual environment active, run these commands.

```powershell
python -m pip check
python manage.py check
python manage.py runserver
```

At this stage, visiting [localhost](http://127.0.0.1:8000/) shows Django's welcome page. Stop the server with Ctrl+C. A successful system check alone doesn't tell you whether migrations have been applied.
