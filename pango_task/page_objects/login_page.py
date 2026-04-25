"""Login page object."""

from pango_task.locators.login_locators import USERNAME_FIELDS, PASSWORD_FIELDS, LOGIN_BUTTONS
from pango_task.page_objects.base_page import BasePage


class LoginPage(BasePage):
    """Encapsulates all login-page interactions."""

    def login(self, username: str, password: str) -> None:
        user_locator = self.first_working_locator(USERNAME_FIELDS)
        pass_locator = self.first_working_locator(PASSWORD_FIELDS)
        login_locator = self.first_working_locator(LOGIN_BUTTONS)

        self.actions.type_text(user_locator, username)
        self.actions.type_text(pass_locator, password)
        self.actions.click(login_locator)
