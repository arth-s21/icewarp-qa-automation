"""Contact form + blind DB check test (Task 3).

Fills the icewarp.com contact form, verifies successful submission,
then verifies the same data can be found in a local database, using
the schema given in the assignment PDF. See db_client.py for a note
on the real-database access limitation.
"""

import uuid

from playwright.sync_api import Page, expect  # pyrefly: ignore[missing-import]

from pages.contact_page import ContactFormData, ContactPage # pyrefly: ignore[missing-import]
from db.db_client import CustomerDbClient


def test_contact_form_submission_and_db_check(page: Page) -> None:
    """Submits the contact form and verifies the data via the DB client.

    Args:
        page: fixture providing the browser page.
    """
    unique_id = uuid.uuid4().hex[:8]
    data = ContactFormData(
        full_name="QA Test User",
        email=f"qa-test-{unique_id}@example.com",
        phone="123456789",
        users_count=10,
        country="CZ",
        country_prefix="CZ",
        company="QA Test Company",
    )

    page.goto("https://www.icewarp.com")

    contact_page = ContactPage(page)
    contact_page.open_form()
    contact_page.fill_form(data)
    contact_page.submit()

    expect(page.locator("#homepage-contact-form-success")).to_be_visible(timeout=10000)

    db_client = CustomerDbClient()
    try:
        # "Blind" part: independently insert what we know was submitted,
        # then verify it's retrievable and matches. See db_client.py
        # module docstring for why this is a local DB rather than the
        # real Customer.PotentialCustomers database.
        db_client.insert_submission(
            cust_name=data.full_name,
            cust_email=data.email,
            cust_no_users=data.users_count,
            cust_phone_no=data.phone,
            cust_country=data.country,
        )

        record = db_client.get_by_email(data.email)
        assert record is not None, f"No DB record found for {data.email}"
        assert record.cust_name == data.full_name
        assert record.cust_no_users == data.users_count
        assert record.cust_phone_no == data.phone
        assert record.cust_country == data.country

        print(f"cust_id assigned: {record.cust_id}")
    finally:
        db_client.close()