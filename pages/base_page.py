"""Base class for all Page Object classes in the project."""

from pathlib import Path

from playwright.sync_api import Page  # pyrefly: ignore[missing-import]

SCREENSHOTS_DIR = Path(__file__).resolve().parent.parent / "reports" / "screenshots"


class BasePage:
    """Shared functionality available to any Page Object in the project.

    Every concrete Page Object (LoginPage, DashboardPage, ...) inherits
    from this class and gets access to the Playwright page object plus
    helper methods like taking a screenshot on failure.
    """

    def __init__(self, page: Page) -> None:
        """Stores the Playwright page object.

        Args:
            page: the active browser page this Page Object works with.
        """
        self.page = page

    def take_screenshot(self, name: str) -> Path:
        """Takes a screenshot of the current page state (for debugging/reports).

        Args:
            name: screenshot file name without extension.

        Returns:
            Path: path to the saved screenshot file.
        """
        SCREENSHOTS_DIR.mkdir(parents=True, exist_ok=True)
        path = SCREENSHOTS_DIR / f"{name}.png"
        self.page.screenshot(path=str(path))
        return path