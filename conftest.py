"""Shared pytest fixtures for Task 1 tests."""

import pytest # pyrefly: ignore[missing-import]
from playwright.sync_api import Page  # pyrefly: ignore[missing-import]

from config import Settings, load_settings
from utils.driver_factory import DriverFactory


@pytest.fixture(scope="session")
def settings() -> Settings:
    """Loads environment configuration once for the whole test run.

    Returns:
        Settings: object with URL/username/password/browser settings.
    """
    return load_settings()


@pytest.fixture()
def page(settings: Settings) -> Page:
    """Opens a new browser page for a single test and closes it afterwards.

    Args:
        settings: environment configuration (from the settings fixture).

    Yields:
        Page: a Playwright page ready to be used in the test.
    """
    with DriverFactory(settings) as browser_page:
        yield browser_page