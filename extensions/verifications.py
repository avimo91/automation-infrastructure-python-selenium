"""Verification methods for test assertions and validations."""

import allure
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import WebDriverWait
from selenium.common.exceptions import TimeoutException
from smart_assertions import soft_assert, verify_expectations
import test_cases.conftest as conf


class Verifications:

    @staticmethod
    @allure.step('verify equality')
    def verify_equals(actual, expected):
        assert actual == expected, f"Verify Equals Failed, Actual: {actual} is not Equals to Expected: {expected}"

    @staticmethod
    @allure.step('verify element is displayed')
    def is_displayed(elem: WebElement):
        assert elem.is_displayed(), f"Verify is Displayed Failed, Element: '{elem.text}' is not Displayed"

    @staticmethod
    @allure.step('soft assert elements visibility')
    def soft_assert(elems):
        for elem in elems:
            soft_assert(elem.is_displayed())
        verify_expectations()

    @staticmethod
    @allure.step('soft verify elements are displayed')
    def soft_displayed(elems):
        failed_elems = []
        for elem in elems:
            if not elem.is_displayed():
                failed_elems.append(elem.get_attribute('aria-label'))
        if len(failed_elems) > 0:
            for failed_elem in failed_elems:
                print(f"Soft Displayed Failed, Elements which have failed: {str(failed_elem)}")
            raise AssertionError('Soft Displayed Failed')

    @staticmethod
    @allure.step('verify number of elements in list')
    def verify_number_of_elements(elems, size):
        assert len(elems) == size, f"Number of elements in list: {len(elems)} does not match expected: {size}"

    @staticmethod
    @allure.step('verify element count')
    def verify_element_count(locator, expected: int, timeout: int = 5):
        try:
            WebDriverWait(conf.driver, timeout).until(
                lambda driver: len(driver.find_elements(*locator)) == expected
            )
        except TimeoutException:
            actual = len(conf.driver.find_elements(*locator))
            raise AssertionError(f"Expected {expected} elements but found {actual}")