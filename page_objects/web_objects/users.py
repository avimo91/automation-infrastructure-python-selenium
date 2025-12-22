from selenium.webdriver.common.by import By

search = (By.CSS_SELECTOR, "input[placeholder^='Search user']")
new_user = (By.CSS_SELECTOR, "a[href='admin/users/create']")
users_list = (By.XPATH, "//table[@role='table']//tbody/tr")
users_breadcrumb = (By.CSS_SELECTOR, "a[data-testid='data-testid Users breadcrumb']")
row_by_user_name = (By.XPATH, "//tr[.//a[normalize-space(text())='test']]")
edit_button = (By.CSS_SELECTOR, "a[aria-label^='Edit user']")
delete  = (By.XPATH, "//button[.//span[text()='Delete user']]")
confirm_delete = (By.CSS_SELECTOR, "button[data-testid='data-testid Confirm Modal Danger Button']")



class Users:
    def __init__(self, driver):
        self.driver = driver

    def get_search(self):
        return self.driver.find_element(search[0], search[1])

    def get_new_user(self):
        return self.driver.find_element(new_user[0], new_user[1])

    def get_users_list(self):
        return self.driver.find_elements(users_list[0], users_list[1])

    def get_user_by_index(self, index):
        return self.get_users_list()[index]

    def get_row_by_user_name(self, user):
        return self.driver.find_element(row_by_user_name[0], row_by_user_name[1].replace('test', str(user)))

    def get_edit_button_by_user_name(self, user):
        return self.get_row_by_user_name(user).find_element(edit_button[0], edit_button[1])

    def get_edit_button_by_index(self, index):
        return self.get_user_by_index(index).find_element(edit_button[0], edit_button[1])

    def get_delete(self):
        return self.driver.find_element(delete[0], delete[1])

    def get_users_breadcrumb(self):
        return self.driver.find_element(users_breadcrumb[0], users_breadcrumb[1])

    def get_confirm_delete(self):
        return self.driver.find_element(confirm_delete[0], confirm_delete[1])
