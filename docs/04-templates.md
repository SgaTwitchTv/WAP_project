# Stage 4 — Navora homepage

[Progress log](README.md) · [Templates](../rentals/templates/rentals/) · [Static files](../rentals/static/rentals/)

## How a request becomes a page

```mermaid
flowchart LR
    A["GET /"] --> B["config/urls.py"] --> C["rentals/urls.py"]
    C --> D["views.home"] --> E["home.html"]
    E -->|extends| F["base.html"]
    F -->|includes| G["navbar.html and footer.html"]
```

The child template fills the title, extra CSS and content blocks. The parent supplies the document structure. Django parses template tags even inside HTML comments, so use Django comments for notes about template syntax. Each template using the static tag loads the static library itself.

## Visual foundation

The global stylesheet defines a navy background, ivory text and gold accents. Cormorant Garamond is used for headings and Manrope for interface text. The fonts currently come from Google Fonts, with local fallback families. The shared container limits line width and uses fluid horizontal padding.

- [Sail emblem](../rentals/static/rentals/images/branding/navora-mark.svg) — transparent SVG for use next to the Navora wordmark.
- [Hero image](../rentals/static/rentals/images/yachts/adriatic-hero.png) — AI-generated illustration of an Adriatic sailing scene. It does not depict a verified fleet vessel.

## Homepage data and links

[The home view](../rentals/views.py) reuses the alphabetical marina list for the departure dropdown and the destination accordion. Each native `details` element exposes the marina address. The fleet preview selects up to four active yachts alphabetically. `select_related("marina")` retrieves their marinas in the same query.

The header and footer share [brand.html](../rentals/templates/rentals/includes/brand.html). On the homepage, fragment links such as `#about` keep the existing query string. On another page, the links include the homepage path. The temporary Plan a trip action leads to the search form until sign-in is implemented.

The GET form retains the marina, dates and guest count on submission. The fleet preview explicitly identifies unfiltered data. Stage 5 will implement the catalogue and filtering. Booking rules and account access are separate stages.

## Responsive design and interaction

- The search form changes from a row to two columns at 72rem and one column at 30rem. About stacks at 48rem. The hero crop shifts towards the yacht on narrow screens.
- At 62rem and below, [main.js](../rentals/static/rentals/js/main.js) exposes a menu button. CSS reads its `aria-expanded` state. Escape closes the menu and restores focus. The links remain visible when JavaScript is unavailable.
- The hero text enters in sequence and marina details animate on expansion. Reduced-motion CSS disables animations, transitions and smooth scrolling.

## Verification

Run `python manage.py test` to check empty data, active fleet visibility, shared branding, saved query values and anchor targets. Tests use a separate database.

In the browser, check the following after layout changes.

1. At desktop width, follow Explore the fleet and expand a marina. Check its address and use Back to top.
2. On a phone, open Menu, press Tab and Escape, then reopen it and follow Our fleet. Check that the page has no horizontal scrolling. Layout checks covered widths from 320 to 1280 CSS pixels.
3. Submit Marina Kornati for six guests, 10–17 July 2027. Verify the values remain and the fleet is labelled as a preview.
4. With reduced motion enabled, confirm that the page loads without entrance effects. The CSS rules were reviewed, but this OS preference was not toggled during testing.
