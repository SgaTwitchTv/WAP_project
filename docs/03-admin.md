# Stage 3 — Managing the fleet in Django admin

[Progress log](README.md) · [Database diagram](02-database.md) · [Admin source](../rentals/admin.py)

A local superuser can access the [admin panel](http://127.0.0.1:8000/admin/). Each model has its own `ModelAdmin` class registered with `@admin.register`. These settings change how staff browse records, so they require no database migration.

## Finding and editing records

| Model | Search by | Filter by | Default order | Edit links |
| --- | --- | --- | --- | --- |
| Marina | Name, city, country | Country, city | Name A–Z | ID, name |
| Yacht | Name, manufacturer, model | Manufacturer, marina, active status | Name A–Z | ID, name |
| Booking | Username, yacht name | Status, yacht, start date | Newest first | ID, yacht |

`list_display` selects columns. `list_display_links` determines which cells open the record. For example, clicking the yacht name in the booking list opens that booking for editing.

## Why booking search initially failed

Searching the foreign keys `user` and `yacht` directly caused a runtime error. Django tried to apply a text lookup to each relationship. Double underscores tell Django which related text field to search.

```mermaid
flowchart LR
    B[Booking] -->|user| U[User]
    U --> N[username]
    B -->|yacht| Y[Yacht]
    Y --> M[name]
```

With `search_fields = ("user__username", "yacht__name")`, staff can enter either a customer's username or a vessel's name. The original configuration passed `python manage.py check`, so testing actual searches was essential.

## Verification

- [x] Confirm that the local superuser is active and all three models are registered.
- [x] Use temporary records to load each list, add form and edit form.
- [x] Test searches by username and yacht name, an unmatched search and filtering by booking status.
- [x] Create a sample marina, then assign a yacht to it. Save a change and reopen the record to verify it persisted.
- [x] Create a sample booking for an existing user and yacht. Check the displayed price and status.
- [x] Using disposable data, confirm that Django blocks deletion of a marina while a yacht references it.

## Deletion protection

Django checks related records before deleting an object. Each of these attempts raised `ProtectedError` in a temporary SQLite database.

| Attempted deletion | Record that blocked it |
| --- | --- |
| Marina Kornati | Natali is based there. |
| Natali | A confirmed booking refers to this yacht. |
| The test customer | The same booking belongs to this user. |

The admin deletion pages for the marina and yacht also showed protected records. To retire a yacht while retaining its booking history, staff can clear `is_active`. The future catalogue must filter on that field.

## Recreating the demo fleet

A [fixture](../rentals/fixtures/fleet.json) is a JSON file containing model names, primary keys and field values. Each yacht's `marina` value points to a marina's primary key. Only the three marinas and four yachts were exported. Accounts and bookings stay local.

With the environment configured, run these commands on a **fresh database**. Loading the fixture into an existing database can overwrite records with matching primary keys.

```powershell
python manage.py migrate
python manage.py loaddata fleet
```

The test import reproduced every fleet field. A temporary staff account edited a marina through the admin and reopened it. A test customer was assigned a confirmed booking for Natali from 10 to 17 July 2027, for six passengers. The manually entered total matched seven days at €440 per day (€3,080). These were one-off checks in memory. Automatic pricing is still planned.

## Sources and pricing

Addresses came from [Marina Kaštela](https://marina-kastela.hr/en/contact/), [Marina Kornati](https://www.marinakornati.com/en/contact) and [ACI Marina Dubrovnik](https://aci-marinas.com/marina/aci-dubrovnik/). The vessel links below point to Croatia Yachting Charter listings. Capacity uses advertised berths.

| Vessel | Marina | Weekly list price, 10–17 July 2027 | Demo daily rate |
| --- | --- | ---: | ---: |
| [Shadow of the wind](https://www.croatia-yachting-charter.com/en/charter/sailboat/hanse-460-shadow-of-the-wind/19963) | Kaštela | €5,940 | €848.57 |
| [Grace II](https://www.croatia-yachting-charter.com/en/charter/motorboat/sealine-f430-grace-ii/12280) | Kaštela | €12,520 | €1,788.57 |
| [Natali](https://www.croatia-yachting-charter.com/en/charter/sailboat/hanse-415-natali/2519) | Kornati | €3,080 | €440.00 |
| [Marion](https://www.croatia-yachting-charter.com/en/charter/sailboat/hanse-455-marion/3096) | ACI Marina Dubrovnik | €4,380 | €625.71 |

The demo divides each weekly price by seven and rounds to cents. It uses fixed rates and excludes discounts, seasonal changes and extra fees. The sample booking is fictional.
