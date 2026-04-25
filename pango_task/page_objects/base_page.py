"""Base page object utilities."""

from __future__ import annotations

from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver

from pango_task.extensions.ui_actions import UiActions


class BasePage:
    """Shared helpers used by page objects."""

    def __init__(self, driver: WebDriver, timeout: int = 10):
        self.driver = driver
        self.actions = UiActions(driver, timeout=timeout)

    def first_working_locator(self, locators: list[tuple[str, str]]) -> tuple[str, str]:
        """Return first locator that resolves to a displayed element."""
        errors: list[str] = []
        for locator in locators:
            try:
                self.actions.find_visible(locator)
                return locator
            except TimeoutException as ex:
                errors.append(f"{locator}: {ex.__class__.__name__}")
        msg = "No locator matched. Checked:\n" + "\n".join(errors)
        raise TimeoutException(msg)
