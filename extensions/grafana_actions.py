"""Grafana-specific UI actions for smart menu handling."""

from selenium.webdriver.remote.webelement import WebElement


class GrafanaActions:
    """Smart actions for Grafana menu elements based on aria-label state."""


    @staticmethod
    def smart_expand(elem: WebElement):
        """Clicks element only if aria-label starts with 'Expand'."""

        if elem.get_attribute("aria-label").startswith("Expand"):
            elem.click()

    @staticmethod
    def smart_open_menu(elem: WebElement):
        """Clicks element only if aria-label equals 'Open menu'."""

        if elem.get_attribute("aria-label") == "Open menu":
            elem.click()
