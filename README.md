# Task 1 — Frontend Automation (IceWarp WebClient)

Automated test suite for IceWarp WebClient using Playwright (Python) and pytest.

## Scenario Covered

1. Login to IceWarp WebClient (email + password, two-step flow)
2. Navigate to Dashboard
3. Create a new file (Document or Spreadsheet) via right-click → New
4. Verify the editor opens and closes correctly
5. Verify the file appears on the Dashboard
6. Delete the file via right-click → Delete → Confirm
7. Verify the file is removed from the Dashboard

Implemented as two test files:
- `tests/test_login.py` — login flow only (steps 1-5)
- `tests/test_dashboard.py` — Dashboard navigation, context menu, and full
  file lifecycle (steps 6-18), parametrized to run for both **Document**
  and **Spreadsheet** file types

## Project Structure

```
config.py                 — reads settings from .env (no hardcoded credentials)
conftest.py                — pytest fixtures (settings, browser page)
pytest.ini                  — pytest config, enables HTML report generation
requirements.txt            — Python dependencies
pages/
  base_page.py              — shared Page Object functionality (screenshots)
  locators.py                — all CSS/attribute selectors, centralized
  login_page.py               — Page Object for the login screen
  dashboard_page.py            — Page Object for Dashboard + file lifecycle
tests/
  test_login.py               — login test
  test_dashboard.py            — Dashboard/file lifecycle tests
reports/                      — generated HTML report + failure screenshots
  (gitignored — generated on each run, not committed)
```

## Setup

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install chromium
```

Copy `.env.example` to `.env` and fill in real values:
```
BASE_URL=https://your-instance.onice.io
IW_USERNAME=user@your-instance.onice.io
IW_PASSWORD=your_password
BROWSER=chromium
HEADLESS=false
```

`.env` is gitignored — credentials are never committed. In CI, the same
variables are supplied via GitLab CI/CD Variables (see `.gitlab-ci.yaml`).

## Running Tests

```bash
pytest -v
```

An HTML report is generated at `reports/report.html` after each run.

## Design Notes

- **Page Object Model**: all page interactions are encapsulated in
  `pages/`, with locators centralized in `pages/locators.py` so markup
  changes only require updating one file.
- **No hardcoded credentials**: all environment-specific values come
  from `.env` / environment variables via `config.py`.
- **Resilient waits**: uses Playwright's built-in auto-waiting plus
  explicit `expect(...).to_be_enabled()` and `wait_for(state="detached")`
  checks where the UI has async behavior (e.g. the Create button only
  becomes enabled after the file name field registers input; the editor
  close button must fully detach before we consider it closed).
- Locators were found by manual DevTools inspection against the real
  instance (no public demo instance exists for IceWarp WebClient).