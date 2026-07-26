"""Factory for creating and properly closing the Playwright browser."""

from playwright.sync_api import Browser, Page, Playwright, sync_playwright  # pyrefly: ignore[missing-import]

from config import Settings


class DriverFactory:
    """Wraps Playwright startup, browser launch, and cleanup.

    Used as a context manager to guarantee the browser is closed and
    Playwright is stopped even if a test fails with an exception.
    """

    def __init__(self, settings: Settings) -> None:
        """Stores the settings the browser will be launched with.

        Args:
            settings: configuration object (URL, browser, headless, etc.).
        """
        self._settings = settings
        self._playwright: Playwright | None = None
        self._browser: Browser | None = None

    def __enter__(self) -> Page:
        """Starts Playwright, launches the browser, opens a new page.

        Returns:
            Page: a ready-to-use browser page.
        """
        self._playwright = sync_playwright().start()
        browser_type = getattr(self._playwright, self._settings.browser)
        self._browser = browser_type.launch(headless=self._settings.headless)
        context = self._browser.new_context()
        page = context.new_page()
        return page

    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        """Closes the browser and stops Playwright.

        Runs always, even if an exception occurred inside the `with`
        block — so no orphaned browser processes are left running.
        """
        if self._browser is not None:
            self._browser.close()
        if self._playwright is not None:
            self._playwright.stop()