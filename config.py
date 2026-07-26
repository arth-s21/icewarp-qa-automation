"""Test environment configuration.

All sensitive and environment-specific parameters (URL, username,
password, browser) are read from environment variables / the .env
file. Nothing is hardcoded in the code, so the same tests can run
against different instances (dev / staging / real server) just by
swapping the .env file.
"""

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass(frozen=True)
class Settings:
    """Immutable container with settings for a single test run.

    Attributes:
        base_url: Base URL of the IceWarp instance (hostname from the
            access-credentials email).
        username: Login of the user the automation runs as.
        password: Password of that user.
        browser: Which Playwright browser to use (chromium/firefox/webkit).
        headless: Whether to run the browser in headless mode.
    """

    base_url: str
    username: str
    password: str
    browser: str
    headless: bool


def load_settings() -> Settings:
    """Reads environment variables and returns a Settings object.

    Returns:
        Settings: fully populated configuration object.

    Raises:
        RuntimeError: if required environment variables are missing —
            this protects against accidentally running with empty
            credentials.
    """
    base_url = os.getenv("BASE_URL")
    username = os.getenv("IW_USERNAME")
    password = os.getenv("IW_PASSWORD")

    missing = [
        name
        for name, value in [
            ("BASE_URL", base_url),
            ("IW_USERNAME", username),
            ("IW_PASSWORD", password),
        ]
        if not value
    ]
    if missing:
        raise RuntimeError(
            f"Missing required environment variables: {', '.join(missing)}. "
            "Check your .env file."
        )

    return Settings(
        base_url=base_url,
        username=username,
        password=password,
        browser=os.getenv("BROWSER", "chromium"),
        headless=os.getenv("HEADLESS", "false").lower() == "true",
    )