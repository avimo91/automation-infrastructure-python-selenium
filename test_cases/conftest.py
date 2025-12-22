"""Pytest configuration and fixtures for WebDriver initialization."""

import os.path
import allure
import pytest
import selenium.webdriver
from applitools.selenium import Eyes
from selenium.webdriver import ActionChains
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.firefox.service import Service
from selenium.webdriver.edge.service import Service
from selenium.webdriver.support.event_firing_webdriver import EventFiringWebDriver
from webdriver_manager.chrome import ChromeDriverManager
from webdriver_manager.firefox import GeckoDriverManager
from webdriver_manager.microsoft import EdgeChromiumDriverManager
from utilities.common_ops import get_data, BASE_PATH, get_time_stamp
from utilities.event_listener import EventListener
from utilities.manage_pages import ManagePages

driver = None
action = None
eyes = Eyes()


@pytest.fixture(scope='class')
def init_web_driver(request):
    """Initializes WebDriver, page objects, and optional Applitools integration."""

    edriver = get_web_driver()
    globals()['driver'] = EventFiringWebDriver(edriver, EventListener())
    driver = globals()['driver']
    driver.maximize_window()
    driver.implicitly_wait(int(get_data('WaitTime')))
    driver.get(get_data('Url'))
    request.cls.driver = driver
    globals()['action'] = ActionChains(driver)
    ManagePages.init_web_pages()
    if get_data('ExecuteApplitools').lower() == 'yes':
        eyes.api_key = get_data('ApplitoolsKey')
        request.cls.eyes = eyes
    yield
    if get_data('ExecuteApplitools').lower() == 'yes':
        eyes.close()
        eyes.abort()
    driver.quit()


def get_web_driver():
    """Returns WebDriver instance based on browser config from data.xml."""

    web_driver = get_data('Browser')
    if web_driver.lower() == 'chrome':
        driver = get_chrome()
    elif web_driver.lower() == 'firefox':
        driver = get_firefox()
    elif web_driver.lower() == 'edge':
        driver = get_edge()
    else:
        driver = None
        raise Exception('Unrecognized Browser')
    return driver


def get_chrome():
    srv = Service(ChromeDriverManager().install())  # Selenium 4.x
    chrome_driver = selenium.webdriver.Chrome(service=srv)  # Selenium 4.x
    # chrome_driver = selenium.webdriver.Chrome(ChromeDriverManager().install)  # Selenium 3.x
    return chrome_driver


def get_firefox():
    srv = Service(executable_path=GeckoDriverManager().install())  # Selenium 4.x
    ff_driver = selenium.webdriver.Firefox(service=srv)  # Selenium 4.x
    # ff_driver = selenium.webdriver.Firefox(GeckoDriverManager().install)  # Selenium 3.x
    return ff_driver


def get_edge():
    srv = Service(EdgeChromiumDriverManager(log_level=20).install())  # Selenium 4.x
    edge_driver = selenium.webdriver.Edge(service=srv)  # Selenium 4.x
    # edge_driver = selenium.webdriver.Edge(EdgeChromiumDriverManager().install)  # Selenium 3.x

    return edge_driver


def pytest_exception_interact(node, call, report):
    """Captures screenshot on test failure and attaches to Allure report."""

    if report.failed:
        if globals()['driver'] is not None:
            image = os.path.join(BASE_PATH, get_data('ScreenshotPath'), f'screen_{get_time_stamp()}.png')
            globals()['driver'].get_screenshot_as_file(image)
            allure.attach.file(image, attachment_type=allure.attachment_type.PNG)
