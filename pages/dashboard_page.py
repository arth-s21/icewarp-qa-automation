"""Page Object for the WebClient main frame / Dashboard navigation
(scenario steps 6-8).
"""

from playwright.sync_api import Page  # pyrefly: ignore[missing-import]

from pages.base_page import BasePage
from pages.locators import DashboardLocators


class DashboardPage(BasePage):
    """Handles waiting for WebClient to finish loading, navigating to
    the Dashboard section, and interacting with the dashboard board.
    """

    def wait_for_webclient_loaded(self) -> None:
        """Waits until the WebClient interface has finished loading.

        Corresponds to step 6. Uses Playwright's network-idle state,
        since IceWarp WebClient doesn't expose a stable loading-spinner
        locator to wait on directly.
        """
        self.page.wait_for_load_state("networkidle")

    def go_to_dashboard(self) -> None:
        """Opens the Dashboard section via the left menu icon.

        Corresponds to step 7. Clicks unconditionally, per the scenario
        wording ("if not [on Dashboard], make sure the program will
        access it") — clicking is harmless even if already there.
        """
        self.page.locator(DashboardLocators.DASHBOARD_MENU_ICON).click()
        self.page.locator(DashboardLocators.DASHBOARD_BOARD).wait_for(state="visible")

    def right_click_on_board(self) -> None:
        """Right-clicks somewhere on the dashboard board. Corresponds to step 8."""
        self.page.locator(DashboardLocators.DASHBOARD_BOARD).click(button="right")