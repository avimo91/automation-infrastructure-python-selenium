import allure
import page_objects.web_objects.users
import page_objects.web_objects.main_page as main
import utilities.manage_pages as page
from extensions.verifications import Verifications
from utilities.common_ops import wait, get_data
from extensions.ui_actions import UiActions
from extensions.grafana_actions import GrafanaActions
from utilities.enums import For, DeleteBy


class WebFlows:

    @staticmethod
    @allure.step('login to grafana flow')
    def login_flow(user: str, password: str):
        UiActions.update_text(page.web_login.get_user_name(), user)
        UiActions.update_text(page.web_login.get_password(), password)
        UiActions.click(page.web_login.get_submit())
        UiActions.click(page.web_login.get_skip())

    @staticmethod
    @allure.step('verify grafana title flow')
    def verify_grafana_title(expected: str):
        wait(For.ELEMENT_EXISTS, main.main_title)
        actual = page.web_main.get_main_title().text
        Verifications.verify_equals(actual, expected)

    @staticmethod
    @allure.step('verify displayed menu button flow using smart-assertion')
    def verify_menu_buttons_flow_smart_assertions():
        elems = [
            page.web_upper_menu.get_new_actions(),
            page.web_upper_menu.get_help_and_links(),
            page.web_upper_menu.get_profile()
        ]
        Verifications.soft_assert(elems)

    @staticmethod
    @allure.step('verify displayed menu button flow using my implementation')
    def verify_menu_buttons_flow():
        elems = [
            page.web_upper_menu.get_new_actions(),
            page.web_upper_menu.get_help_and_links(),
            page.web_upper_menu.get_profile()
        ]
        Verifications.soft_displayed(elems)

    @staticmethod
    @allure.step('go to users flow')
    def open_users():
        GrafanaActions.smart_open_menu(page.web_left_menu.get_grafana_menu_button())
        GrafanaActions.smart_expand(page.web_left_menu.get_administration_toggle())
        GrafanaActions.smart_expand(page.web_left_menu.get_users_and_access_toggle())
        UiActions.click(page.web_left_menu.get_users_link())

    @staticmethod
    @allure.step('create new user flow')
    def create_user(name, email, user, password):
        UiActions.click(page.web_users.get_new_user())
        UiActions.update_text(page.web_new_user.get_name(), name)
        UiActions.update_text(page.web_new_user.get_email(), email)
        UiActions.update_text(page.web_new_user.get_user_name(), user)
        UiActions.update_text(page.web_new_user.get_password(), password)
        UiActions.click(page.web_new_user.get_create_user())
        UiActions.click(page.web_users.get_users_breadcrumb())

    @staticmethod
    @allure.step('verify number of users in table flow')
    def verify_number_of_users(expected: int):
        Verifications.verify_element_count(
            page_objects.web_objects.users.users_list,
            expected
        )

    @staticmethod
    @allure.step('search user from users table flow')
    def search_user(search_value):
        UiActions.clear(page.web_users.get_search())
        UiActions.update_text(page.web_users.get_search(), search_value)

    @staticmethod
    @allure.step('delete user from users table flow')
    def delete_user(delete_by, value):
        if delete_by == DeleteBy.USER:
            UiActions.click(page.web_users.get_edit_button_by_user_name(value))
        elif delete_by == DeleteBy.INDEX:
            UiActions.click(page.web_users.get_edit_button_by_index(value))
        wait(For.ELEMENT_DISPLAYED, page_objects.web_objects.users.delete)
        UiActions.click(page.web_users.get_delete())
        UiActions.click(page.web_users.get_confirm_delete())

    @staticmethod
    @allure.step('go to home flow')
    def grafana_home(self):
        self.driver.get(get_data('Url'))