# Stage 2 — Yacht rental database

[Progress log](README.md) · [Setup](01-setup.md) · [Model source](../rentals/models.py)

**Implemented for a single rental company.** Staff manage the fleet. Each booking links a customer to a yacht. The [initial migration](../rentals/migrations/0001_initial.py) creates all three rental tables and depends on Django's user model.

## How the models work

- Django supplies the primary keys. The foreign keys use `PROTECT` so deleting a marina with yachts, a yacht with bookings or a customer with bookings raises a protection error.
- Reverse relationships give access to `marina.yachts.all()`, `yacht.bookings.all()` and `user.bookings.all()`. Each model has a readable `__str__` label for admin forms.
- Model validators set the minimum year to 1800, capacity and passengers to 1, and both prices to 0.01. Prices use decimal fields. Direct calls to `save()` do not automatically run every validator.
- Bookings default to pending. Other choices are confirmed, cancelled and completed. Django records the creation time automatically. Calculating the total, enforcing capacity and checking dates are future booking tasks.

## Relationships

```mermaid
erDiagram
    MARINA ||--o{ YACHT : hosts
    YACHT ||--o{ BOOKING : receives
    USER ||--o{ BOOKING : makes

    MARINA {
        int id PK
        string name
        string city
        string country
        string address
    }
    YACHT {
        int id PK
        int marina_id FK
        string name
        string manufacturer
        string model
        int production_year
        int capacity
        decimal daily_price
        string description
        boolean is_active
    }
    BOOKING {
        int id PK
        int yacht_id FK
        int user_id FK
        date start_date
        date end_date
        int passengers
        decimal total_price
        string status
        string special_requests
        datetime created_at
    }
    USER {
        int id PK
        string username
        string email
    }
```

Read the first line as “one marina can host zero or more yachts, and each yacht belongs to exactly one marina.” The same pattern links a booking to exactly one yacht and one user.

**PK** means primary key, the unique identifier of a row. **FK** means foreign key, a reference to another row. For example, a Django field named `marina` on `Yacht` would normally create a database column named `marina_id`. Two yachts can share the same marina without duplicating its address.

## What each record represents

| Model | Fields | Meaning |
| --- | --- | --- |
| Marina | `name`, `city`, `country`, `address` | Identifies the base where customers collect the yacht. |
| Yacht | `name`, `manufacturer`, `model`, `production_year` | Identifies an individual vessel and its design. Two yachts can share a model. |
| Yacht | `capacity`, `daily_price`, `description` | Maximum passengers, rental rate per day and catalogue text. |
| Yacht | `is_active` | Whether staff currently offer the vessel for rental. |
| Booking | `start_date`, `end_date`, `passengers` | Rental period and group size. The group must fit the yacht. |
| Booking | `total_price`, `status` | Agreed price and reservation state. Storing the agreed price preserves it if the daily rate changes. |
| Booking | `special_requests`, `created_at` | Optional customer notes and the time the booking was created. |
| User | `username`, `email` | Selected fields from Django's built-in account model. Only Marina, Yacht and Booking are custom models. |

## Why availability depends on dates

Suppose an active yacht has a confirmed reservation from July 10 to July 15. It can still be available on July 20. A single availability flag cannot answer both queries. The booking logic will need to check the yacht's active status and look for overlapping reservations that block the requested dates.

## Catalogue availability rules (stage 5.6)

- Another customer can collect the yacht on the previous customer's return date.
- Pending and confirmed bookings block overlapping searches. Cancelled and completed bookings do not.
- See [catalogue search](05-catalogue.md) for the overlap query. Booking creation will need to recheck availability.

## Open decisions for booking logic

- What should happen to existing bookings if staff retire a yacht?

## Implementation checklist

- [x] Define `Marina` with its name, city, country and address.
- [x] Add `__str__` so staff see a label such as “Marina Gdynia (Gdynia)” when choosing a marina.
- [x] Define `Yacht` with a foreign key to `Marina`.
- [x] Define `Booking` with foreign keys to the yacht and customer.
- [x] Generate the migration with `python manage.py makemigrations rentals`.
- [x] Inspect the generated SQL with `python manage.py sqlmigrate rentals 0001`.
- [x] Apply migrations with `python manage.py migrate` and verify with `python manage.py showmigrations rentals`.

## How to verify the schema

`makemigrations` writes Python instructions, `sqlmigrate` previews SQL and `migrate` applies pending changes to the local database. Commit the migration file and keep the SQLite file local.

Run `python manage.py makemigrations --check --dry-run` to detect model changes missing from migration files. Run `python manage.py showmigrations rentals` to confirm that `0001_initial` has an `[X]` beside it.
