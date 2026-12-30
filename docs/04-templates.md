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

## Checkpoint

- [x] Render the homepage through the named route and shared templates.
- [x] Define global typography, responsive sizing and keyboard focus styles.
- [x] Verify both assets with Django's findstatic command.
- [ ] Integrate the navigation, hero, search interface and footer.
- [ ] Check small screens, keyboard navigation and reduced motion.
