"""Locators for the IceWarp WebClient login screen.

Kept in a separate module so that if the markup changes, we only
need to update the values here — not touch the Page Object logic.
"""


class LoginLocators:
    """Selectors for login screen elements (based on data-hook attributes)."""

    EMAIL_INPUT = '[data-hook="email"]'
    CONTINUE_BUTTON = '[data-hook="validate-email"]'
    PASSWORD_INPUT = '[data-hook="password"]'
    SIGN_IN_BUTTON = '[data-hook="validate-password"]'


class DashboardLocators:
    """Selectors for the WebClient main frame and Dashboard navigation."""

    DASHBOARD_MENU_ICON = "#gui\\.frm_main\\.filter\\#D"
    DASHBOARD_BOARD = ".react-grid-layout"


class ContextMenuLocators:
    """Selectors for the dashboard right-click context menu."""

    NEW = '[data-key="new"]'
    DOCUMENT = '[data-key="document"]'
    SPREADSHEET = '[data-key="spreadsheet"]'
    PRESENTATION = '[data-key="presentation"]'


class FileCreationLocators:
    """Selectors for the file-creation dialog (steps 9-10)."""

    FILE_NAME_INPUT = "#gui\\.gw\\#name"
    CREATE_BUTTON = "#gui\\.gw\\.x_btn_ok\\#main"

class EditorLocators:
    """Selectors for the document/spreadsheet/presentation editor window."""

    CLOSE_BUTTON = '#gui\\.doc\\#rem'