# Stage 5 — Yacht catalogue

[Progress log](README.md) · [Models](../rentals/models.py) · [Migration 0002](../rentals/migrations/0002_yacht_bathrooms_yacht_cabins_yacht_image_and_more.py)

## 5.1 — Specifications and images

The migration adds five optional fields to existing yachts. This preserves records without inventing unknown specifications.

| Field | Meaning |
| --- | --- |
| `yacht_type` | Sailing yacht, motor yacht or catamaran. Templates can show the label with `get_yacht_type_display`. |
| `length` | Overall length in metres, to two decimal places. |
| `cabins`, `bathrooms` | A blank count means unknown. Zero means the yacht has none. |
| `image` | One optional photo. Pillow supports image validation. The database stores a relative file name. |

Both rental migrations were applied locally. All four yachts and the booking remained after migration. The existing homepage tests passed.

## 5.2 — Media checklist

- [x] Configure the upload directory and its public URL prefix.
- [x] Serve uploaded images in development and ignore local uploads in Git.
- [x] Upload a test image through the admin and open its saved link.
- [x] When building cards, check that a yacht has an image before reading its URL.

In development, the project URL configuration serves files under `MEDIA_ROOT` at `/media/`. The yacht field adds the `yachts/` subdirectory. Git ignores the local media directory.

Codex tested all four admin fieldsets and the yacht type filter with an in-memory database. A PNG uploaded through the admin was saved in a temporary directory, and requesting its link returned the original bytes. No local fleet records were changed.

The fleet fixture contains records. Image files must be distributed separately if demo records reference them.

## 5.2.6 — Fleet reference data

The linked Croatia Yachting Charter listings supply the specifications. Bathrooms use the listed WC count. The four images in [demo_media/yachts](../demo_media/yachts/) are AI-generated illustrations, so label them as illustrative when displaying them. Codex researched the values, generated the artwork and checked all four files with Django's image form field.

| Listing | Type | Length (m) | Cabins | Bathrooms | Demo image |
| --- | --- | ---: | ---: | ---: | --- |
| [Grace II](https://www.croatia-yachting-charter.com/en/charter/motorboat/sealine-f430-grace-ii/12280) | Motor yacht | 13.55 | 3 | 2 | grace-ii.png |
| [Marion](https://www.croatia-yachting-charter.com/en/charter/sailboat/hanse-455-marion/3096) | Sailing yacht | 13.95 | 4 | 2 | marion.png |
| [Natali](https://www.croatia-yachting-charter.com/en/charter/sailboat/hanse-415-natali/2519) | Sailing yacht | 12.40 | 3 | 2 | natali.png |
| [Shadow of the wind](https://www.croatia-yachting-charter.com/en/charter/sailboat/hanse-460-shadow-of-the-wind/19963) | Sailing yacht | 14.60 | 4 | 4 | shadow-of-the-wind.png |

Codex populated the four existing yachts through Django admin and refreshed [fleet.json](../rentals/fixtures/fleet.json). An isolated test loaded three marinas and four yachts. All four media URLs returned the original image bytes.

### Restore the demo on a fresh checkout

After configuring the environment, run these PowerShell commands from the project root with the virtual environment active. Use an empty database and a fresh media directory because matching primary keys and files can be overwritten.

```powershell
python manage.py migrate
New-Item -ItemType Directory -Path media -Force
Copy-Item -Recurse -Path demo_media/yachts -Destination media/
python manage.py loaddata fleet
```

The fixture stores relative paths such as `yachts/natali.png`. Copying the files separately allows Django to serve them from `MEDIA_ROOT`.

## 5.3–5.4 — Fleet page

The navbar and homepage hero link to the named route `rentals:yacht_list` at `/yachts/`. The view lists active yachts alphabetically and loads their marinas in the same query. The [template](../rentals/templates/rentals/yacht_list.html) skips missing images and unknown measurements.

## 5.5 — Catalogue filters

```text
GET /yachts/?marina=1&guests=8
    → YachtFilterForm validates the query parameters
    → yacht_list applies every supplied filter to active yachts
    → the template renders the selected values and matching cards
```

The [form](../rentals/forms.py) checks marina IDs against the database and yacht types against the model choices. The [view](../rentals/views.py) uses `__gte` for minimum guest capacity and minimum cabins, and `__lte` for the maximum daily price in euros. These comparisons include the boundary value. A blank budget skips the price filter. A zero budget still applies.

Invalid input shows field errors and hides results. A valid search with no matches suggests changing the filters. Clear filters opens the catalogue without query parameters. Searches require no database changes.

Codex implemented filtering, responsive styles and five catalogue tests. All eight Django tests passed. A local test request for eight guests at Marina Kaštela returned only Shadow of the wind.

## 5.6 — Date availability

Leave both dates blank to browse all active yachts that meet the other filters. Entering either date requires both. Check-out must come after check-in. The form validates the pair in `clean()` before the view searches bookings.

A pending or confirmed booking conflicts when **both** conditions hold on the same booking.

```text
booking.start_date < requested.end_date
booking.end_date   > requested.start_date
```

For a booking from July 10 to July 15, the yacht can return on July 10 from an earlier trip or depart on July 15 for the next one. A July 12–16 request conflicts. Cancelled and completed bookings do not block dates.

The view selects conflicting yacht IDs in a database subquery and excludes them from the filtered fleet. Search does not reserve a yacht. Booking creation must check availability again when saving.

Codex implemented the date fields, validation, query, layout adjustments and five availability tests. All 13 tests passed using a temporary database.

## 5.7–5.8.2 — Homepage search and catalogue filters

The homepage now submits marina, dates and guests to the catalogue via GET. The catalogue heading counts matching yachts and hides the count when validation fails.

Codex added the homepage form destination assertion and styled the catalogue filters in [catalogue.css](../rentals/static/rentals/css/catalogue.css). The underlined fields use gold for focus and pink for errors. Apply filters submits the form and Clear filters opens the catalogue without parameters.

All 13 tests passed. In a desktop browser, submitting only a check-in date highlighted the missing check-out field. Clearing the filters restored all four yachts.

## 5.8.3–5.8.8 — Cards and responsive catalogue

Each article groups the illustration and type, yacht name and model, specifications, marina and daily price. The template checks optional fields individually. Unknown measurements disappear, while zero cabins remains a meaningful value. A placeholder fills the image area when no upload is set.

The image wrapper clips the hover zoom. The effect runs only on devices with hover support when the visitor allows motion. The grid switches to one column at 48rem. On narrow phones the date filters also stack. Cards have no detail link yet because the project has no yacht detail route.

| Search state | Next action |
| --- | --- |
| Invalid input | Review the highlighted fields |
| Valid filters with no matches | Show all yachts |
| Empty unfiltered catalogue | Return to the homepage |

Codex implemented the cards, styles and empty states, extended the tests and reviewed the browser layout at 320, 390, 820 and 1280 pixels. All four demo images loaded. A zero budget showed no matches and the reset link restored all four yachts. All 16 Django tests passed, including missing images, zero cabins, grouped prices and an empty database.

## 5.9 — Final review

Stage 5 is complete. Codex removed the unused homepage search notice style and added tests for navigation back to homepage sections and combining all seven filters. In the demo fixture, the seven-filter search returns Natali and clearing it restores the four-yacht count.

All 18 tests passed. Django found no missing or unapplied migrations, and pip reported no broken dependencies. Codex also verified the [setup guide](../README.md) using the existing Python environment and a temporary project copy with a new secret, SQLite database and media directory. The fixture loaded three marinas and four yachts. Each image response matched its packaged file. Marina Kaštela with eight guests returned only Shadow of the wind.

The catalogue displays availability at search time. Individual yacht pages and creating reservations remain separate work.
