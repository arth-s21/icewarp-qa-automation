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

@pytest.mark.parametrize("file_type", ["document", "spreadsheet"])
def test_create_new_file(page: Page, settings: Settings, file_type: str) -> None:
    """Full file lifecycle: create, close editor, verify present, delete, verify gone.

    Covers scenario steps 9-18, parametrized to run for both Document
    and Spreadsheet file types, per the "run for both options" requirement.

    Args:
        page: fixture providing the browser page.
        settings: fixture providing configuration (URL/username/password).
        file_type: parametrized file type ("document" or "spreadsheet").
    """
    login_page = LoginPage(page, settings.base_url)
    login_page.login(settings.username, settings.password)

    dashboard_page = DashboardPage(page)
    dashboard_page.wait_for_webclient_loaded()
    dashboard_page.go_to_dashboard()

    file_name = dashboard_page.create_new_file(file_type)
    print(f"Created file: {file_name}")

    dashboard_page.close_editor()

    assert dashboard_page.is_file_on_dashboard(file_name), (
        f"Expected file '{file_name}' to be visible on the dashboard after creation"
    )

    dashboard_page.delete_file(file_name)

    assert not dashboard_page.is_file_on_dashboard(file_name), (
        f"Expected file '{file_name}' to be gone from the dashboard after deletion"
    )