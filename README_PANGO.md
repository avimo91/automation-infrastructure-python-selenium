# Pango Parking Manager E2E (Web-Only, POM + Workflows)

This suite is **web-only** and completely separated from the repository's legacy Appium/Grafana tests.

## Architecture

- `pango_task/locators` — locator-only layer
- `pango_task/extensions` — reusable UI actions (explicit waits)
- `pango_task/page_objects` — page behavior layer
- `pango_task/workflows` — business flows layer
- `pango_tests` — pytest tests + dedicated fixtures for this web app

## Why you saw an Appium error before

The previous test was placed under `test_cases/`, and pytest automatically loaded `test_cases/conftest.py`,
which imports Appium. That is why you got an Appium-related import error even for a web test.

Now tests are in `pango_tests/` with their own `pango_tests/conftest.py`, so they run independently.

## Run from terminal

```bash
pip install -r requirements.txt
pytest pango_tests -v
```

## Run from PyCharm

1. Open **Run | Edit Configurations**.
2. Add new **Python tests > pytest** configuration.
3. Set **Target** to: `pango_tests`.
4. Working directory: project root.
5. (Optional) Env vars:
   - `PANGO_URL=http://localhost:5000`
   - `PANGO_USERNAME=admin`
   - `PANGO_PASSWORD=password`
   - `HEADLESS=false` (for visible browser)
6. Run.

## Environment variables

- `PANGO_URL` (default: `http://localhost:5000`)
- `PANGO_USERNAME` (default: `admin`)
- `PANGO_PASSWORD` (default: `password`)
- `HEADLESS` (`true`/`false`, default: `true`)
