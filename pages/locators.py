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