"""Locators for login page with fallback selectors for stability."""

from selenium.webdriver.common.by import By

USERNAME_FIELDS = [
    (By.ID, "username"),
    (By.NAME, "username"),
    (By.CSS_SELECTOR, "input[placeholder*='user' i]"),
    (By.XPATH, "//label[contains(translate(.,'USERNAME','username'),'user')]/following::input[1]"),
]

PASSWORD_FIELDS = [
    (By.ID, "password"),
    (By.NAME, "password"),
    (By.CSS_SELECTOR, "input[type='password']"),
    (By.XPATH, "//label[contains(translate(.,'PASSWORD','password'),'pass')]/following::input[1]"),
]

LOGIN_BUTTONS = [
    (By.CSS_SELECTOR, "button[type='submit']"),
    (By.XPATH, "//button[contains(.,'Login') or contains(.,'Sign in') or contains(.,'Log in')]"),
]
