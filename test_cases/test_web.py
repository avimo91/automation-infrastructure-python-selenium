import allure
import pytest
from utilities.common_ops import get_data
from utilities.enums import DeleteBy
from workflows.web_flows import WebFlows
from utilities.data_provider import get_search_test_data as data


@pytest.mark.usefixtures('init_web_driver')
class TestWeb:

    @allure.title('Test01: Verify Login to Grafana')
    @allure.description('This test validates the login process to the Grafana dashboard.')
    def test_verify_login(self):
        WebFlows.login_flow(get_data('UserName'), get_data('Password'))
        WebFlows.verify_grafana_title('Welcome to Grafana')

    @allure.title('Test02: Verify Upper Menu Buttons')
    @allure.description('This test ensures that all navigation buttons in the menu are visible.')
    def test_verify_upper_menu(self):
        WebFlows.verify_menu_buttons_flow()
        WebFlows.verify_menu_buttons_flow_smart_assertions()

    @allure.title('Test03: Verify New User Creation')
    @allure.description('This test creates new users and validates the updated user count.')
    def test_verify_new_user(self):
        WebFlows.open_users()
        WebFlows.create_user('Avi', 'avi@gmail.com', 'avi_user', '11111')
        WebFlows.create_user('Noam', 'noam@gmail.com', 'noam_user', '22222')
        WebFlows.verify_number_of_users(3)

    @allure.title('Test04: Filter Users (Data-Driven Testing)')
    @allure.description('This test filters users using an external CSV data source.')
    @pytest.mark.parametrize("search_value, expected_users", data())
    def test_search_ddt(self, search_value, expected_users):
        WebFlows.open_users()
        WebFlows.search_user(search_value)
        WebFlows.verify_number_of_users(int(expected_users))

    @allure.title('Test05: Verify User Deletion')
    @allure.description('This test validates the ability to remove users by different locators.')
    def test_verify_deleted_user(self):
        WebFlows.open_users()
        WebFlows.delete_user(DeleteBy.INDEX, 2)
        WebFlows.delete_user(DeleteBy.USER, 'avi_user')
        WebFlows.verify_number_of_users(1)

    @allure.title('Test06: Visual Validation of Users Table')
    @allure.description('This test verifies the users table UI using Applitools Visual AI.')
    @pytest.mark.skipif(get_data('ExecuteApplitools').lower() == 'no', reason='Visual Testing is disabled')
    def test_visual_verify_deleted_users(self):
        self.eyes.open(self.driver, 'Grafana', 'Users Table Visual Test')
        WebFlows.open_users()
        self.eyes.check_window('Users Table Screen')

    def teardown_method(self):
        WebFlows.grafana_home(self)