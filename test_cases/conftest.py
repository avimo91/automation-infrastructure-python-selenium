"""Pytest configuration and fixtures for WebDriver initialization."""

import os.path
import allure
import appium
import pytest
import selenium.webdriver
import appium.webdriver
from appium.webdriver.common.touch_action import TouchAction
from appium.webdriver.common.multi_action import MultiAction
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
action2 = None
m_action = None
mobile_size = None
eyes = Eyes()  # Applitools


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


@pytest.fixture(scope='class')
def init_mobile_driver(request):
    """Initializes Appium mobile driver for Android/iOS testing."""

    edriver = get_mobile_driver()
    globals()['driver'] = EventFiringWebDriver(edriver, EventListener())
    driver = globals()['driver']
    driver.implicitly_wait(int(get_data('WaitTime')))
    request.cls.driver = driver
    globals()['action'] = TouchAction(driver)
    request.cls.action = globals()['action']
    globals()['action2'] = TouchAction(driver)
    request.cls.action2 = globals()['action2']
    globals()['m_action'] = MultiAction(driver)
    request.cls.m_action = globals()['m_action']
    globals()['mobile_size'] = driver.get_window_size()
    request.cls.mobile_size = globals()['mobile_size']

    ManagePages.init_mobile_pages()
    yield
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


def get_mobile_driver():
    """Returns Appium driver instance based on mobile OS from data.xml."""

    if get_data('MobileDevice').lower() == 'android':
        driver = get_android(get_data('Udid'))
    elif get_data('MobileDevice').lower() == 'ios':
        driver = get_ios(get_data('Udid'))

    else:
        driver = None
        raise Exception('Wrong input, unrecognized mobile OS')
    return driver


def get_chrome():
    srv = Service(ChromeDriverManager().install())  # Selenium 4.x
    chrome_driver = selenium.webdriver.Chrome(service=srv)  # Selenium 4.x
    # chrome_driver = selenium.webdriver.Chrome(ChromeDriverManager().install())  # Selenium 3.x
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


def get_android(udid):
    """Creates Appium driver for Android device with specified UDID."""

    dc = {}
    dc['udid'] = udid
    dc['appPackage'] = get_data('AppPackage')
    dc['appActivity'] = get_data('AppActivity')
    dc['platformName'] = 'android'
    android_driver = appium.webdriver.Remote(get_data('AppiumServer'), dc)
    return android_driver


def get_ios(udid):
    """Creates Appium driver for iOS device with specified UDID."""

    dc = {}
    dc['udid'] = udid
    dc['bundleId'] = get_data('BundleID')
    dc['platformName'] = 'ios'
    ios_driver = appium.webdriver.Remote(get_data('AppiumServer'), dc)
    return ios_driver


def pytest_exception_interact(node, call, report):
    """Captures screenshot on test failure and attaches to Allure report."""

    if report.failed:
        if globals()['driver'] is not None: # this exception from API test
            image = os.path.join(BASE_PATH, get_data('ScreenshotPath'), f'screen_{get_time_stamp()}.png')
            globals()['driver'].get_screenshot_as_file(image)
            allure.attach.file(image, attachment_type=allure.attachment_type.PNG)
