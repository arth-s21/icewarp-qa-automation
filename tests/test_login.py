"""Login test for IceWarp WebClient (scenario steps 1-5).

This is the first, smallest verifiable piece of the overall scenario;
Dashboard, file creation and deletion will be added on top of this in
later iterations.
"""

from playwright.sync_api import Page, expect  # pyrefly: ignore[missing-import]

from config import Settings
from pages.locators import LoginLocators
from pages.login_page import LoginPage


def test_login_with_valid_credentials(page: Page, settings: Settings) -> None:
    """Verifies that login succeeds with valid credentials.

    Args:
        page: fixture providing the browser page.
        settings: fixture providing configuration (URL/username/password).
    """
    login_page = LoginPage(page, settings.base_url)

    login_page.login(settings.username, settings.password)

    # After a successful login, the sign-in form should disappear.
    expect(page.locator(LoginLocators.SIGN_IN_BUTTON)).to_be_hidden(timeout=15000)