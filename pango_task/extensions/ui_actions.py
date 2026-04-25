"""Reusable UI action wrappers with explicit waits."""

from __future__ import annotations

from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as ec


class UiActions:
    """Centralized actions for stability and reduced duplication."""

    def __init__(self, driver: WebDriver, timeout: int = 10):
        self.driver = driver
        self.wait = WebDriverWait(driver, timeout)

    def click(self, locator: tuple[str, str]) -> None:
        self.wait.until(ec.element_to_be_clickable(locator)).click()

    def type_text(self, locator: tuple[str, str], value: str, clear_first: bool = True) -> None:
        element = self.wait.until(ec.visibility_of_element_located(locator))
        if clear_first:
            element.clear()
        element.send_keys(value)

    def find_visible(self, locator: tuple[str, str]) -> WebElement:
        return self.wait.until(ec.visibility_of_element_located(locator))

    def find_all(self, locator: tuple[str, str]) -> list[WebElement]:
        return self.wait.until(lambda drv: drv.find_elements(*locator))

    def optional_text(self, locator: tuple[str, str]) -> str | None:
        elements = self.driver.find_elements(*locator)
        if not elements:
            return None
        text = elements[0].text.strip()
        return text or None
