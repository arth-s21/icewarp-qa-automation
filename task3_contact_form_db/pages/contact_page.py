"""Page Object for the icewarp.com homepage contact form."""

from dataclasses import dataclass

from playwright.sync_api import Page  # pyrefly: ignore[missing-import]

from pages.locators import ContactFormLocators


@dataclass(frozen=True)
class ContactFormData:
    """Holds the values entered into the contact form.

    Attributes:
        full_name: contact's full name (text).
        email: contact's email address (text).
        phone: contact's phone number (text).
        users_count: number of users the company has (integer).
        country: two-letter country code selected in the dropdown (text).
        country_prefix: two-letter country code used for phone prefix (text).
        company: company name (text).
        message: message body (text).
    """

    full_name: str
    email: str
    phone: str
    users_count: int
    country: str
    country_prefix: str
    company: str
    message: str = "Ignore this – this is just the test"


class ContactPage:
    """Encapsulates filling out and submitting the homepage contact form."""

    def __init__(self, page: Page) -> None:
        """Stores the Playwright page this Page Object operates on.

        Args:
            page: the active browser page.
        """
        self.page = page

    def open_form(self) -> None:
        """Clicks the button that reveals the contact form.

        Corresponds to steps 2-3 of the scenario (opening and verifying
        the form is visible).
        """
        self.page.locator(ContactFormLocators.OPEN_FORM_BUTTON).click()
        self.page.locator(ContactFormLocators.FORM_CONTAINER).wait_for(state="visible")

    def fill_form(self, data: ContactFormData) -> None:
        """Fills in all required fields of the contact form.

        Corresponds to steps 4-5 of the scenario.

        Args:
            data: the values to enter into the form.
        """
        self.page.locator(ContactFormLocators.FULL_NAME).fill(data.full_name)
        self.page.locator(ContactFormLocators.EMAIL).fill(data.email)
        self.page.locator(ContactFormLocators.USERS).fill(str(data.users_count))
        self.page.locator(ContactFormLocators.COUNTRY_PREFIX).select_option(data.country_prefix)
        self.page.locator(ContactFormLocators.PHONE).fill(data.phone)
        self.page.locator(ContactFormLocators.COUNTRY).select_option(data.country)
        self.page.locator(ContactFormLocators.COMPANY).fill(data.company)
        self.page.locator(ContactFormLocators.MESSAGE).fill(data.message)

    def submit(self) -> None:
        """Submits the form. Corresponds to step 6."""
        self.page.locator(ContactFormLocators.SUBMIT_BUTTON).click()

    def is_submission_successful(self) -> bool:
        """Checks whether the success message is visible after submit.

        Corresponds to step 7 (verify no error message is present).

        Returns:
            bool: True if the success message appeared.
        """
        return self.page.locator(ContactFormLocators.SUCCESS_MESSAGE).is_visible()