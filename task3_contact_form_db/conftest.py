"""Pytest fixtures for Task 3 tests."""

import pytest # pyrefly: ignore [missing-import]
from playwright.sync_api import sync_playwright, Page  # pyrefly: ignore[missing-import]


@pytest.fixture()
def page() -> Page:
    """Opens a new browser page for a single test and closes it afterwards.

    Yields:
        Page: a Playwright page ready to be used in the test.
    """
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        page = browser.new_page()
        yield page
        browser.close()