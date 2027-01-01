# Yacht rental development notes

**Stages 1–5 complete.** The homepage search opens a filterable catalogue with date availability.

| Stage | Status | Notes |
| --- | --- | --- |
| 1. Django project and local environment | Complete | [How the project starts](01-setup.md) |
| 2. Models and migrations | Complete | [Database diagram and field definitions](02-database.md) |
| 3. Administration panel | Complete | [Admin configuration and test checklist](03-admin.md) |
| 4. Homepage | Complete | [Templates, styles and assets](04-templates.md) |
| 5. Catalogue | Complete | [Yacht specifications, media and filters](05-catalogue.md) |

## Progress log

| Commit | What changed | How it was checked |
| --- | --- | --- |
| `37815f9` | Prepared the Python environment and recorded dependencies. | Compared `pip freeze` with `requirements.txt` and ran `pip check`. |
| `53508ff` | Created the Django project, registered the apps and loaded configuration from the environment. | Django's system check passed. The test client received HTTP 200 on the welcome page. |
| `d76eb3c` | Started the rental models and added the first two stage guides. | Reviewed model fields and relationships. |
| `e6b80b1` | Completed the models and added the initial migration. | Inspected SQL and confirmed that SQLite had applied the migration. |
| `debdbe5` | Registered the models, fixed booking search and exported the fleet fixture. | Verified search, filters, admin saves, protected relationships and a clean fixture import. |
| `96089d7`, `0755b2f`, `d494039` | Created the frontend structure, templates and global CSS. | Checked the rendered homepage and reviewed the saved styles. |
| `c0ab993`, `879ebcd` | Added the hero, search interface, marina list, About section and footer. | Checked the live desktop page and submitted a sample GET request. |
| `0252791` | Added responsive layouts, menu controls, motion, a shared brand include and a fleet preview. | Browser checks and three Django tests passed. |
| `7d85568` | Extended Yacht, added Pillow and packaged demo media. | Migration 0002 applied. Four yachts and one booking remained. Three homepage tests passed. |
| Stages 5.2–5.5 | Added demo media, the fleet page and five optional filters. | Eight tests passed. Checked a combined marina and guest search against local data. |
| Stage 5.6 | Added optional check-in and check-out dates to catalogue search. | All 13 tests passed, including overlaps, same-day handovers, statuses, price and date validation. |
| Stages 5.7–5.8 | Connected homepage search, styled the catalogue and added responsive cards and empty states. | All 16 tests passed. Browser checks covered four widths and clearing a search with no matches. |
| Stage 5.9 | Reviewed the catalogue and documented setup in the project README. | All 18 tests passed. A temporary copy loaded the fleet and served all four illustrations. |

## Before each commit

- Update the numbered guide for the current stage. Start a new guide when the stage changes.
- Explain the changes, decisions and relevant files. Update diagrams when relationships or workflows change.
- Record checks that passed, any remaining work and how AI helped.
- Check the staged changes with `git diff --cached --stat`. Include the guide with the code it describes.

## AI assistance

- **Stage 1.** Codex explained setup commands, checked dependencies, edited environment settings and created the local configuration and shared template.
- **Stage 2.** Codex proposed the schema, gave example code for all three models, reviewed the implementation and checked the migration and SQL.
- **Stage 3.** Codex provided a Marina admin example, suggested settings for yachts and bookings, reproduced a search error and tested the correction using temporary records. It researched the fleet, drafted descriptions, exported the sample fixture and tested admin writes and protected deletions in memory.
- **Stage 4.** Codex suggested routing, template and CSS examples, created empty files, implemented the initial header and footer, and helped debug template comments. It generated design concepts and the hero image and drew the SVG mark. Codex also supplied examples for the search, destinations and About sections. It implemented the responsive styles, navigation script, motion, shared branding, GET value retention, fleet preview and homepage tests, and checked the layout in a browser.
- **Stage 5.** Codex helped design the fields and media setup, checked migrations, researched demo specifications, generated illustrations and populated the fixture. It supplied template and routing examples, connected the hero link, implemented the filters, date checks, card layout and responsive styles, added tests and verified the demo setup. The [stage guide](05-catalogue.md) records the individual steps.
- Codex drafted and updated these development notes.
