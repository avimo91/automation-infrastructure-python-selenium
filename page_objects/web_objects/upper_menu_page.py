from selenium.webdriver.common.by import By

home = (By.LINK_TEXT, 'Home')
dashboards = (By.LINK_TEXT, 'Dashboards')
search = (By.XPATH,"//button[normalize-space()='Search...']" )
new_actions = (By.CSS_SELECTOR, "button[aria-label='New']")
help_and_links = (By.CSS_SELECTOR, "button[aria-label='Help']")
profile = (By.CSS_SELECTOR, "button[aria-label='Profile']")


class UpperMenuPage:
    def __init__(self, driver):
        self.driver = driver

    def get_home(self):
        return self.driver.find_element(home[0], home[1])

    def get_dashboards(self):
        return self.driver.find_element(dashboards[0], dashboards[1])

    def get_search(self):
        return self.driver.find_element(search[0], search[1])

    def get_new_actions(self):
        return self.driver.find_element(new_actions[0], new_actions[1])

    def get_help_and_links(self):
        return self.driver.find_element(help_and_links[0], help_and_links[1])

    def get_profile(self):
        return self.driver.find_element(profile[0], profile[1])
