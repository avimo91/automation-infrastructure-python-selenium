"""Dashboard page object for start/end parking flows."""

from __future__ import annotations

from selenium.webdriver.common.by import By

from pango_task.locators.dashboard_locators import (
    ACTIVE_TABLE_ROWS,
    ERROR_BANNERS,
    PAGE_READY_MARKERS,
    PLATE_FIELDS,
    SLOT_FIELDS,
    START_BUTTONS,
)
from pango_task.page_objects.base_page import BasePage


class DashboardPage(BasePage):
    """Encapsulates dashboard interactions and validations."""

    def wait_until_loaded(self) -> None:
        self.first_working_locator(PAGE_READY_MARKERS)

    def start_parking(self, plate: str, slot: str) -> None:
        plate_locator = self.first_working_locator(PLATE_FIELDS)
        slot_locator = self.first_working_locator(SLOT_FIELDS)
        start_locator = self.first_working_locator(START_BUTTONS)

        self.actions.type_text(plate_locator, plate)
        self.actions.type_text(slot_locator, slot)
        self.actions.click(start_locator)

    def is_plate_active(self, plate: str) -> bool:
        for locator in ACTIVE_TABLE_ROWS:
            for row in self.driver.find_elements(*locator):
                if plate.strip().lower() in row.text.strip().lower():
                    return True
        return False

    def end_parking(self, plate: str) -> None:
        # End action button within active row.
        end_button = (
            By.XPATH,
            "//tr[.//*[contains(normalize-space(.), \"%s\")]]"
            "//button[contains(.,'End') or contains(.,'Finish') or contains(.,'Stop')]" % plate,
        )
        self.actions.click(end_button)

    def slot_active_count(self, slot: str) -> int:
        xpath = "//tr[.//*[contains(normalize-space(.), \"%s\")]]" % slot
        return len(self.driver.find_elements(By.XPATH, xpath))

    def get_error_banner(self) -> str | None:
        for locator in ERROR_BANNERS:
            text = self.actions.optional_text(locator)
            if text:
                return text
        return None
