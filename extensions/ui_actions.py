import allure
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support.ui import Select
import test_cases.conftest as conf


class UiActions:

    @staticmethod
    @allure.step('click on element')
    def click(elem: WebElement):
        elem.click()

    @staticmethod
    @allure.step('double click on element')
    def double_click(elem: WebElement):
        conf.action.double_click(elem).perform()

    @staticmethod
    @allure.step('right click on element')
    def right_click(elem: WebElement):
        conf.action.context_click(elem).perform()

    @staticmethod
    @allure.step('update text')
    def update_text(elem: WebElement, value: str):
        elem.send_keys(value)

    @staticmethod
    @allure.step('clear text field')
    def clear(elem: WebElement):
        elem.clear()

    @staticmethod
    @allure.step('clear and type text')
    def clear_and_type(elem: WebElement, value: str):
        elem.clear()
        elem.send_keys(value)

    @staticmethod
    @allure.step('get element text')
    def get_text(elem: WebElement) -> str:
        return elem.text

    @staticmethod
    @allure.step('hover over element')
    def hover(elem: WebElement):
        conf.action.move_to_element(elem).perform()

    @staticmethod
    @allure.step('hover over two elements')
    def mouse_hover(elem1: WebElement, elem2: WebElement):
        conf.action.move_to_element(elem1).move_to_element(elem2).click().perform()

    @staticmethod
    @allure.step('scroll to element')
    def scroll_to_element(elem: WebElement):
        conf.driver.execute_script("arguments[0].scrollIntoView(true);", elem)

    @staticmethod
    @allure.step('drag and drop')
    def drag_and_drop(elem1: WebElement, elem2: WebElement):
        conf.action.drag_and_drop(elem1, elem2).perform()

    @staticmethod
    @allure.step('select by visible text')
    def select_by_text(elem: WebElement, text: str):
        Select(elem).select_by_visible_text(text)

    @staticmethod
    @allure.step('upload file')
    def upload_file(elem: WebElement, path: str):
        elem.send_keys(path)

    @staticmethod
    @allure.step('refresh page')
    def refresh():
        conf.driver.refresh()

    @staticmethod
    @allure.step('accept alert')
    def accept_alert():
        conf.driver.switch_to.alert.accept()

    @staticmethod
    @allure.step('dismiss alert')
    def dismiss_alert():
        conf.driver.switch_to.alert.dismiss()
