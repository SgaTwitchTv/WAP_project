# Yacht rental development notes

**Current stage — 2 of 18.** The four `Marina` fields are defined in [rentals/models.py](../rentals/models.py). Next, give each marina a readable name with `__str__`.

| Stage | Status | Notes |
| --- | --- | --- |
| 1. Django project and local environment | Complete | [How the project starts](01-setup.md) |
| 2. Models and migrations | Design in progress | [Database diagram and field definitions](02-database.md) |
| 3. Administration panel | Planned | Register the models and check that staff can edit records. |

## Progress log

| Commit | What changed | How it was checked |
| --- | --- | --- |
| `37815f9` | Prepared the Python environment and recorded dependencies. | Compared `pip freeze` with `requirements.txt` and ran `pip check`. |
| `53508ff` | Created the Django project, registered the apps and loaded configuration from the environment. | Django's system check passed. The test client received HTTP 200 on the welcome page. |

For each new stage, record what changed, why it was chosen and how to verify it. Keep proposed features marked as planned until the code exists.

## AI assistance

Codex explained the setup commands, reviewed the local environment and ran checks. It edited the environment settings, created the local `.env` and the shared `.env.example`, proposed the database design and a sample `Marina` model, and drafted these notes. Update this record as work continues.
