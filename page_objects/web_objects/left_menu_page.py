from selenium.webdriver.common.by import By

grafana_icon = (By.ID, "mega-menu-toggle")
grafana_menu_button = (By.CSS_SELECTOR, "button[id*='mega-menu']")
home_menu = (By.XPATH, "//p[normalize-space()='Home']")
bookmarks = (By.XPATH, "//p[normalize-space()='Bookmarks']")
starred = (By.XPATH, "//p[normalize-space()='Starred']")
dashboards = (By.XPATH, "//p[normalize-space()='Dashboards']")
explore = (By.XPATH, "//p[normalize-space()='Explore']")
drilldown = (By.XPATH, "//p[normalize-space()='Drilldown']")
alerting = (By.XPATH, "//p[normalize-space()='Alerting']")
connections = (By.XPATH, "//p[normalize-space()='Connections']")
administration = (By.XPATH, "//p[normalize-space()='Administration']")
administration_toggle = (By.CSS_SELECTOR, "button[aria-label*='Administration']")
users_and_access = (By.XPATH, "//p[normalize-space()='Users and access']")
users_and_access_toggle = (By.CSS_SELECTOR, "button[aria-label*='Users and access']")
users_link = (By.XPATH, "//p[normalize-space()='Users']")


class LeftMenuPage:
    def __init__(self, driver):
        self.driver = driver

    def get_grafana_icon(self):
        return self.driver.find_element(grafana_icon[0], grafana_icon[1])

    def get_grafana_menu_button(self):
        return self.driver.find_element(grafana_menu_button[0], grafana_menu_button[1])

    def get_home_menu(self):
        return self.driver.find_element(home_menu[0], home_menu[1])

    def get_bookmarks(self):
        return self.driver.find_element(bookmarks[0], bookmarks[1])

    def get_starred(self):
        return self.driver.find_element(starred[0], starred[1])

    def get_dashboards(self):
        return self.driver.find_element(dashboards[0], dashboards[1])

    def get_explore(self):
        return self.driver.find_element(explore[0], explore[1])

    def get_drilldown(self):
        return self.driver.find_element(drilldown[0], drilldown[1])

    def get_alerting(self):
        return self.driver.find_element(alerting[0], alerting[1])

    def get_connections(self):
        return self.driver.find_element(connections[0], connections[1])

    def get_administration(self):
        return self.driver.find_element(administration[0], administration[1])

    def get_administration_toggle(self):
        return self.driver.find_element(administration_toggle[0], administration_toggle[1])

    def get_users_and_access(self):
        return self.driver.find_element(users_and_access[0], users_and_access[1])

    def get_users_and_access_toggle(self):
        return self.driver.find_element(users_and_access_toggle[0], users_and_access_toggle[1])

    def get_users_link(self):
        return self.driver.find_element(users_link[0], users_link[1])
