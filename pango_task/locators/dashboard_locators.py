"""Locators for parking dashboard flows."""

from selenium.webdriver.common.by import By

PAGE_READY_MARKERS = [
    (By.XPATH, "//h1[contains(.,'Parking') or contains(.,'Dashboard')]"),
    (By.XPATH, "//button[contains(.,'Start Parking') or contains(.,'Start')]"),
]

PLATE_FIELDS = [
    (By.ID, "plate"),
    (By.NAME, "plate"),
    (By.CSS_SELECTOR, "input[placeholder*='plate' i]"),
    (By.XPATH, "//label[contains(translate(.,'PLATE','plate'),'plate')]/following::input[1]"),
]

SLOT_FIELDS = [
    (By.ID, "slot"),
    (By.NAME, "slot"),
    (By.CSS_SELECTOR, "input[placeholder*='slot' i]"),
    (By.XPATH, "//label[contains(translate(.,'SLOT','slot'),'slot')]/following::input[1]"),
]

START_BUTTONS = [
    (By.XPATH, "//button[contains(.,'Start Parking') or contains(.,'Start')]"),
]

ACTIVE_TABLE_ROWS = [
    (By.XPATH, "//table[.//th[contains(.,'Active') or contains(.,'Plate')]]//tbody/tr"),
    (By.XPATH, "//tbody/tr"),
]

ERROR_BANNERS = [
    (By.CSS_SELECTOR, ".alert-danger, .error, .toast-error, [role='alert']"),
    (By.XPATH, "//*[contains(@class,'error') or contains(.,'already') or contains(.,'invalid')]"),
]
