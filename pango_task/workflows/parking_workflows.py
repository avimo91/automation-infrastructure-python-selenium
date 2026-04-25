"""Business-level parking workflows."""

from __future__ import annotations

import time

from pango_task.page_objects.dashboard_page import DashboardPage
from pango_task.page_objects.login_page import LoginPage


class ParkingWorkflows:
    """Business workflows composed from page-object actions."""

    def __init__(self, driver):
        self.driver = driver
        self.login_page = LoginPage(driver)
        self.dashboard_page = DashboardPage(driver)

    @staticmethod
    def unique_plate(prefix: str = "QA") -> str:
        return f"{prefix}-{int(time.time() * 1000) % 1_000_000:06d}"

    @staticmethod
    def unique_slot() -> str:
        return str(int(time.time() * 1000) % 900 + 100)

    def login_as_admin(self, username: str, password: str) -> None:
        self.login_page.login(username, password)
        self.dashboard_page.wait_until_loaded()

    def start_parking_and_assert_active(self, plate: str, slot: str) -> None:
        self.dashboard_page.start_parking(plate, slot)
        assert self.dashboard_page.is_plate_active(plate), f"Plate {plate} is not active after start."

    def end_parking_and_assert_not_active(self, plate: str) -> None:
        self.dashboard_page.end_parking(plate)
        assert not self.dashboard_page.is_plate_active(plate), f"Plate {plate} is still active after ending parking."

    def assert_cannot_double_park_same_slot(self, existing_plate: str, new_plate: str, slot: str) -> None:
        self.start_parking_and_assert_active(existing_plate, slot)
        self.dashboard_page.start_parking(new_plate, slot)

        slot_count = self.dashboard_page.slot_active_count(slot)
        message = self.dashboard_page.get_error_banner() or ""
        assert slot_count <= 1 or "already" in message.lower(), (
            f"Expected slot conflict for slot {slot}; active rows: {slot_count}, message: {message!r}"
        )
