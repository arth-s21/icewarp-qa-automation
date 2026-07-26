"""Page Object for the WebClient main frame / Dashboard navigation
(scenario steps 6-17).
"""

import uuid

from playwright.sync_api import Page, expect  # pyrefly: ignore[missing-import]

from pages.base_page import BasePage
from pages.locators import (
    ContextMenuLocators,
    DashboardFileLocators,
    DashboardLocators,
    EditorLocators,
    FileActionsLocators,
    FileCreationLocators,
)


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

    def create_new_file(self, file_type: str) -> str:
        """Creates a new file via right-click -> New -> file_type. Steps 9-10.

        Args:
            file_type: one of "document", "spreadsheet", "presentation" —
                matches the data-key values in the context menu.

        Returns:
            str: the unique file name that was generated and entered.
        """
        type_locator = {
            "document": ContextMenuLocators.DOCUMENT,
            "spreadsheet": ContextMenuLocators.SPREADSHEET,
            "presentation": ContextMenuLocators.PRESENTATION,
        }[file_type]

        self.right_click_on_board()
        self.page.locator(ContextMenuLocators.NEW).hover()
        self.page.locator(type_locator).click()

        file_name = f"qa-test-{file_type}-{uuid.uuid4().hex[:8]}"
        name_input = self.page.locator(FileCreationLocators.FILE_NAME_INPUT)
        name_input.wait_for(state="visible")
        name_input.click()
        name_input.press_sequentially(file_name, delay=50)

        create_button = self.page.locator(FileCreationLocators.CREATE_BUTTON)
        expect(create_button).to_be_enabled(timeout=5000)
        create_button.click()

        self.page.wait_for_timeout(3000)  # даём время редактору появиться

        return file_name

    def close_editor(self) -> None:
        """Closes the document/spreadsheet/presentation editor. Corresponds to step 12."""
        close_button = self.page.locator(EditorLocators.CLOSE_BUTTON)
        close_button.click()
        close_button.wait_for(state="detached", timeout=10000)

    def is_file_on_dashboard(self, file_name: str) -> bool:
        """Checks whether a file tile with the given name is visible. Step 13.

        Args:
            file_name: file name without extension, as returned by
                create_new_file.

        Returns:
            bool: True if the file tile is present on the board.
        """
        return self.page.locator(DashboardFileLocators.file_tile(file_name)).count() > 0

    def delete_file(self, file_name: str) -> None:
        """Right-clicks a file tile and deletes it, confirming the dialog.

        Corresponds to steps 14-17.

        Args:
            file_name: file name without extension, as returned by
                create_new_file.
        """
        tile = self.page.locator(DashboardFileLocators.file_tile(file_name))
        tile.click(button="right")

        self.page.locator(FileActionsLocators.DELETE).click()
        self.page.locator(FileActionsLocators.CONFIRM_DELETE).click()