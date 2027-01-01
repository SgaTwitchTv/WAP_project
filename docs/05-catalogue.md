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
- [ ] When building cards, check that a yacht has an image before reading its URL.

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
