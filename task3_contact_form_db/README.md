# Task 3 — Contact Form + Blind DB Check

Automated test that fills the icewarp.com homepage contact form,
verifies successful submission, then verifies the same data can be
found in a database via a "blind" check, retrieving the generated
`cust_id`.

## Scenario Covered

1. Navigate to icewarp.com
2. Open the contact form (via the "Contact sales" button — see
   Assumptions below)
3. Verify the form is visible
4. Fill in all required fields
5. Enter the required test message
6. Submit the form
7. Verify no error message is present
8. **Blind DB check**: verify the submitted data is present in the
   database and retrieve the generated `cust_id`

## Setup

Uses the same shared `.venv` as Task 1 — no separate installation
needed. From this folder:

```bash
pytest -v -s
```

An HTML report is generated at `reports/report.html`.

## Project Structure

```
conftest.py              — pytest fixture for the browser page
pytest.ini                 — pytest config, HTML report generation
pages/
  locators.py               — CSS selectors for the contact form
  contact_page.py            — Page Object for filling/submitting the form
db/
  schema.sql                 — PotentialCustomers table schema (from assignment PDF)
  db_client.py                — SQLite client: insert + verify submissions
tests/
  test_contact_form.py         — the end-to-end test
```

## Libraries Used

- `playwright` — browser automation
- `pytest` / `pytest-html` — test runner and HTML reporting
- `sqlite3` (Python standard library) — local database for the blind
  DB check

## Assumptions & Known Limitations

This task required access the author didn't have (no real database
credentials, and the assignment names a "Contact us" left-menu item
that doesn't exist on the current site). Rather than skip the task or
guess silently, the following documented substitutions were made:

- **No access to the real `Customer.PotentialCustomers` database.**
  A local SQLite database with the exact schema given in the
  assignment PDF is used instead, to demonstrate the same
  insert/verify logic. Switching to the real database only requires
  changing the connection in `db/db_client.py` — the query logic is
  unchanged.
- **`cust_role` column has no corresponding form field.** The contact
  form has no role/position field, so this column is filled with a
  fixed placeholder (`"N/A"`) rather than guessed.
- **"Contact us" menu item.** The assignment describes clicking
  "Contact us" in the left primary menu; the current site has no such
  menu item. The `#contact-sales-button`, which is the only button
  that opens the contact form, is used instead.
- **Test data uses a unique, clearly-labeled email per run**
  (`qa-test-<random>@example.com`) since this test submits to
  icewarp.com's real, production contact form.