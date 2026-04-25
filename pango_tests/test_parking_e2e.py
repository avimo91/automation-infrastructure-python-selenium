"""End-to-end tests for the Parking Manager assignment app."""

from __future__ import annotations

import pytest

from pango_task.workflows.parking_workflows import ParkingWorkflows


@pytest.mark.usefixtures("browser")
class TestPangoParkingE2E:
    """High-value business scenarios for the parking manager app."""

    @pytest.fixture(autouse=True)
    def _setup_flows(self):
        self.flows = ParkingWorkflows(self.driver)

    def test_start_and_end_parking_happy_path(self):
        plate = self.flows.unique_plate("E2E")
        slot = self.flows.unique_slot()

        self.flows.login_as_admin(self.username, self.password)
        self.flows.start_parking_and_assert_active(plate, slot)
        self.flows.end_parking_and_assert_not_active(plate)

    def test_cannot_double_park_same_slot(self):
        existing_plate = self.flows.unique_plate("FIRST")
        new_plate = self.flows.unique_plate("SECOND")
        slot = self.flows.unique_slot()

        self.flows.login_as_admin(self.username, self.password)
        self.flows.assert_cannot_double_park_same_slot(existing_plate, new_plate, slot)
