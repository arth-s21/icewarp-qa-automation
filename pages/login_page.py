"""Page Object for the IceWarp WebClient login screen (scenario steps 1-5)."""

from playwright.sync_api import Page  # pyrefly: ignore[missing-import]

from pages.base_page import BasePage
from pages.locators import LoginLocators


class LoginPage(BasePage):
    """Encapsulates actions on the two-step login screen.

    Login in IceWarp WebClient is a two-step process: first the email
    is entered and confirmed with the "Continue" button, then (once the
    server has validated the email) the password field appears along
    with the "Sign In" button.
    """

    def __init__(self, page: Page, base_url: str) -> None:
        """Stores the page and the base URL of the instance.

        Args:
            page: the active browser page.
            base_url: URL of the IceWarp instance (hostname from the
                access-credentials email).
        """
        super().__init__(page)
        self._base_url = base_url

    def open(self) -> None:
        """Opens the login page at base_url. Corresponds to step 1."""
        self.page.goto(self._base_url)
        self.page.locator(LoginLocators.EMAIL_INPUT).wait_for(state="visible")

    def fill_username(self, username: str) -> None:
        """Enters the email into the login field. Corresponds to step 2.

        Args:
            username: the user's email.
        """
        self.page.locator(LoginLocators.EMAIL_INPUT).fill(username)

    def click_continue(self) -> None:
        """Clicks the email-confirmation button. Corresponds to step 3.

        Waits for the password field to appear afterwards, since the
        screen updates asynchronously.
        """
        self.page.locator(LoginLocators.CONTINUE_BUTTON).click()
        self.page.locator(LoginLocators.PASSWORD_INPUT).wait_for(state="visible")

    def fill_password(self, password: str) -> None:
        """Enters the password. Corresponds to step 4.

        Args:
            password: the user's password.
        """
        self.page.locator(LoginLocators.PASSWORD_INPUT).fill(password)

    def click_sign_in(self) -> None:
        """Clicks the final sign-in button. Corresponds to step 5."""
        self.page.locator(LoginLocators.SIGN_IN_BUTTON).click()

    def login(self, username: str, password: str) -> None:
        """Runs the full login scenario (steps 1-5) in one call.

        Args:
            username: the user's email.
            password: the user's password.
        """
        self.open()
        self.fill_username(username)
        self.click_continue()
        self.fill_password(password)
        self.click_sign_in()