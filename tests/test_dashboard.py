"""Dashboard navigation and context-menu test (scenario steps 6-8).

Builds on top of the login flow, then verifies we can reach the
Dashboard and open the right-click context menu on the board.
"""
# pyrefly: ignore [missing-import]
import pytest

from playwright.sync_api import Page  # pyrefly: ignore[missing-import]

from config import Settings
from pages.dashboard_page import DashboardPage
from pages.login_page import LoginPage


def test_dashboard_context_menu_opens(page: Page, settings: Settings) -> None:
    """Logs in, navigates to Dashboard, and right-clicks on the board.

    Args:
        page: fixture providing the browser page.
        settings: fixture providing configuration (URL/username/password).
    """
    login_page = LoginPage(page, settings.base_url)
    login_page.login(settings.username, settings.password)

    dashboard_page = DashboardPage(page)
    dashboard_page.wait_for_webclient_loaded()
    dashboard_page.go_to_dashboard()
    dashboard_page.right_click_on_board()

    # Take a screenshot so we can visually confirm the context menu
    # (with "New") actually appeared, since we don't yet have a
    # confirmed locator for the menu itself.
    dashboard_page.take_screenshot("after_right_click")

def test_create_new_file(page: Page, settings: Settings) -> None:
    """Logs in, navigates to Dashboard, creates a document, and closes the editor.

    Args:
        page: fixture providing the browser page.
        settings: fixture providing configuration (URL/username/password).
    """
    login_page = LoginPage(page, settings.base_url)
    login_page.login(settings.username, settings.password)

    dashboard_page = DashboardPage(page)
    dashboard_page.wait_for_webclient_loaded()
    dashboard_page.go_to_dashboard()

    file_name = dashboard_page.create_new_file("document")
    print(f"Created file: {file_name}")

    dashboard_page.close_editor()
    dashboard_page.take_screenshot("after_close_editor")