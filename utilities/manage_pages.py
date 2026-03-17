"""Page object initializer for centralized page instance management."""

import test_cases.conftest as conf
from page_objects.mobile_objects.calculator_page import CalculatorPage
from page_objects.mobile_objects.saved_page import SavedPage
from page_objects.web_objects.left_menu_page import LeftMenuPage
from page_objects.web_objects.login_page import LoginPage
from page_objects.web_objects.main_page import MainPage
from page_objects.web_objects.new_user_page import NewUserPage
from page_objects.web_objects.upper_menu_page import UpperMenuPage
from page_objects.web_objects.users import Users

# Web Object
web_login = None
web_main = None
web_upper_menu = None
web_left_menu = None
web_users = None
web_new_user = None

# Mobile Object
mobile_calculator = None
mobile_saved = None


class ManagePages:
    """Initializes all page object instances for test usage."""

    @staticmethod
    def init_web_pages():
        globals()['web_login'] = LoginPage(conf.driver)
        globals()['web_main'] = MainPage(conf.driver)
        globals()['web_upper_menu'] = UpperMenuPage(conf.driver)
        globals()['web_left_menu'] = LeftMenuPage(conf.driver)
        globals()['web_users'] = Users(conf.driver)
        globals()['web_new_user'] = NewUserPage(conf.driver)

    @staticmethod
    def init_mobile_pages():
        globals()['mobile_calculator'] = CalculatorPage(conf.driver)
        globals()['mobile_saved'] = SavedPage(conf.driver)
